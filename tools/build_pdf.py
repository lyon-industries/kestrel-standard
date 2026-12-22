"""Build the two KOS print editions with Python 3.10+ and PyMuPDF 1.27.2.2.

From the publication directory, run python3 tools/build_pdf.py after the JSON build.
All fonts are embedded from the same distribution. No system fonts or network access.
"""
from dataclasses import dataclass
from datetime import date
from functools import lru_cache
import json
from pathlib import Path
import re

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.0-draft.1"
DIST = ROOT / "dist"
SOURCE = DIST / f"kos-{VERSION}.json"
CANONICAL = f"https://kestrel.lyon-industries.no/standard/{VERSION}"
REPOSITORY = "https://github.com/lyon-industries/kestrel-standard"
REVISION = "KOS Revision 1"
W, H = 595.276, 841.89  # A4 in points
L, R, TEXT = 51, W - 51, 137
TOP, BOTTOM = 82, 766
BLACK, GREY, HAIR = .065, .31, .66
FONTS = {name: pdf.Font(code) for name, code in
         dict(Roman="tiro", Sans="helv", Bold="hebo", Mono="cour", Code="cobo").items()}


def check(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=8192)
def width(s, face, size):
    return FONTS[face].text_length(s, fontsize=size)


def wrap(s, face, size, measure):
    """Break only at word boundaries. Discourage short last lines and ragged edges."""
    words = s.split()
    n = len(words)
    gap = width(" ", face, size)
    costs, ends = [float("inf")] * n + [0], [0] * n
    for i in reversed(range(n)):
        used = -gap
        for j in range(i, n):
            used += gap + width(words[j], face, size)
            if used > measure + .01:
                break
            excess = measure - used
            if j == n - 1:
                excess = max(0, measure * .32 - used) * 2 if i else 0
            score = measure**2 + excess**2 + costs[j + 1]
            if score < costs[i]:
                costs[i], ends[i] = score, j + 1
        check(ends[i] > i, f"Word exceeds the measure: {words[i]}")
    lines, i = [], 0
    while i < n:
        lines.append(" ".join(words[i:ends[i]]))
        i = ends[i]
    return lines


@dataclass
class Block:
    height: float
    lines: list
    clause: dict | None = None


def paragraph(text, size, leading, face="Roman", measure=R-TEXT):
    return [(TEXT, size + i * leading, line, face, size)
            for i, line in enumerate(wrap(text, face, size, measure))]


def chapter_blocks(chapter):
    """Each paragraph and each complete requirement is indivisible."""
    headings = paragraph(chapter["title"], 29, 32)
    headings.insert(0, (L, 29, chapter["number"], "Roman", 29, GREY))
    blocks = [Block(headings[-1][1] + 18, headings)]
    for p in chapter["intro"]:
        lines = paragraph(p, 12, 15)
        blocks.append(Block(lines[-1][1] + 12, lines))
    for req in chapter["requirements"]:
        y = 12
        lines = [(L, y + 12, req["id"], "Code", 10)]
        for key, label, face, size, leading, after in [
            ("title", "", "Bold", 13, 15.4, 6),
            ("rule", "", "Roman", 11.9, 14.6, 6),
            ("evidence", "Evidence", "Sans", 10, 13.2, 6),
            ("failure", "Critical failure", "Sans", 10, 13.2, 10),
        ]:
            if label:
                lines.append((L, y + size, label, "Bold", 9, GREY))
            for line in wrap(req[key], face, size, R-TEXT):
                lines.append((TEXT, y + size, line, face, size))
                y += leading
            y += after
        blocks.append(Block(y, lines, req))
    return blocks


def paginate(blocks, capacity, chapter=False):
    """Minimize sheets, then balance white space and avoid isolated endings."""
    n = len(blocks)

    @lru_cache(None)
    def plan(start):
        if start == n:
            return (0, 0, [])
        best, used = None, 0
        for stop in range(start + 1, n + 1):
            used += blocks[stop-1].height
            if used > capacity:
                break
            if chapter and start == 0 and stop < min(n, 2):
                continue
            rest = plan(stop)
            if rest is None:
                continue
            sheets, cost, breaks = rest
            cost += (capacity - used) ** 2
            if stop == n and start and stop - start == 1:
                cost += capacity**2
            if chapter and stop < n and not blocks[stop-1].clause:
                if not blocks[stop].clause:
                    cost += .18 * capacity**2
            candidate = (1 + sheets, cost, [stop] + breaks)
            if best is None or candidate < best:
                best = candidate
        return best

    result = plan(0)
    check(result, "An indivisible paragraph, heading or clause exceeds the page area")
    return [blocks[a:b] for a, b in zip([0] + result[2], result[2])]


class Book:
    def __init__(self, data):
        self.data = data
        self.doc = pdf.open()
        self.date = date.fromisoformat(data["date"])
        self.dated = f"{self.date.day} December {self.date.year}"
        self.status = data["status"] + "   /   " + data["edition"]
        with pdf.open(ROOT / "assets" / "kestrel.svg") as svg:
            self.logo = pdf.open("pdf", svg.convert_to_pdf())
            self.logo[0].recolor(components=1)
        self.links, self.outline, self.targets = [], [], {}
        self.pages = []

    def new(self, section=None):
        self.pages.append(section)
        self.page = self.doc.new_page(width=W, height=H)
        return self.page.number

    def put(self, x, y, text, face="Sans", size=10, shade=BLACK, right=False):
        span = width(text, face, size)
        if right:
            x -= span
        check(x >= L-1 and x+span <= R+1 and size <= y <= H-24, f"Out of bounds: {text}")
        check(all(FONTS[face].has_glyph(ord(c)) for c in text), f"Unsupported glyph: {text}")
        self.page.insert_font(fontname=face, fontbuffer=FONTS[face].buffer)
        self.page.insert_text((x, y), text, fontsize=size, fontname=face, color=(shade,))
        return (x-2, y-size-2, x+span+2, y+4)

    def rule(self, y, shade=HAIR, weight=.5, left=L, right=R):
        self.page.draw_line((left, y), (right, y), color=(shade,), width=weight)

    def signature(self, y, w):
        h = w * self.logo[0].rect.height / self.logo[0].rect.width
        self.page.show_pdf_page(pdf.Rect(L, y, L+w, y+h), self.logo, 0)

    def anchor(self, key, title, y=0, level=1):
        check(key not in self.targets, f"Duplicate destination: {key}")
        self.targets[key] = (self.page.number, y)
        self.outline.append([level, title, self.page.number + 1,
                             dict(kind=pdf.LINK_GOTO, page=self.page.number, to=pdf.Point(0, y))])

    def link(self, box, target):
        self.links.append((self.page.number, pdf.Rect(box), target))

    def urls(self, y):
        for label, url in [("Edition", CANONICAL), ("Source", REPOSITORY)]:
            self.put(L, y, label, "Bold", 9, GREY)
            self.link(self.put(TEXT, y, url, "Sans", 9.6), url)
            y += 17

    def cover(self):
        self.new()
        self.anchor("cover", self.data["title"])
        self.signature(45, 132)
        self.put(R, 65, REVISION, "Bold", 10.5, right=True)
        self.rule(97, BLACK, 1)
        name, subtitle = self.data["title"].split(" ", 1)
        self.put(L, 204, name, "Roman", 64)
        self.put(L, 268, subtitle, "Roman", 64)
        # Open curves in a shared envelope. Each stroke remains vector artwork.
        shape = self.page.new_shape()
        for i in range(33):
            t = i / 32
            shape.draw_bezier((L, 450 + t*116), (230, 447 - t*75),
                              (347, 578 - t*132), (R, 330 + t*62))
            shape.finish(color=(.21,), width=.48, closePath=False)
        shape.commit()
        self.rule(625, BLACK, 1)
        for x, label, value in [(L, "STATUS", self.data["status"]),
                                (208, "EDITION", VERSION), (377, "DATE", self.dated)]:
            self.put(x, 651, label, "Bold", 8.5, GREY)
            self.put(x, 675, value, "Roman", 16)
        self.rule(712)
        self.urls(737)
        self.link(self.put(L, 800, "Contents", "Bold", 9), "contents")
        self.put(R, 800, "01", "Code", 10, right=True)

    def headers(self):
        for i, section in enumerate(self.pages):
            if section is None:
                continue
            self.page = self.doc[i]
            self.put(L, 47, section, "Bold", 9.5)
            self.link(self.put(R-107, 47, "Contents", "Sans", 9, GREY, True), "contents")
            if "index" in self.targets:
                self.link(self.put(R, 47, "Requirement index", "Sans", 9, GREY, True), "index")
            self.rule(60, BLACK, .8)
            self.rule(780)
            self.link(self.put(L, 800, REVISION, "Bold", 9), "cover")
            self.put(TEXT, 800, self.status, "Sans", 9, GREY)
            self.put(R, 800, f"{i+1:02d} / {len(self.pages):02d}", "Code", 10, right=True)

    def chapter(self, ch):
        name = ch["number"] + "   " + ch["title"]
        for i, blocks in enumerate(paginate(chapter_blocks(ch), BOTTOM-TOP, True)):
            self.new(name if i else self.data["title"])
            if not i:
                self.anchor("chapter-" + ch["number"], name)
            # Share spare space across clause boundaries, within a fixed limit.
            spare = BOTTOM - TOP - sum(b.height for b in blocks)
            gap = min(24, spare/max(1, sum(b.clause is not None for b in blocks[1:])))
            y = TOP
            for j, block in enumerate(blocks):
                if block.clause:
                    req = block.clause
                    if j:
                        y += gap
                    self.anchor(req["id"], req["id"] + "   " + req["title"], max(0, y-26), 2)
                    if j:
                        self.rule(y, .38, .6)
                    self.rule(y, BLACK, 1.5, L, L+24)
                for x, dy, *args in block.lines:
                    self.put(x, y+dy, *args)
                    if x == TEXT:
                        line, face, size = args[:3]
                        for match in re.finditer(r"\bKOS-[A-Z0-9]+\.\d+\b", line):
                            left = x + width(line[:match.start()], face, size)
                            right = left + width(match.group(), face, size)
                            self.link((left, y+dy-size, right, y+dy+3), match.group())
                y += block.height

    def contents(self):
        chapters = self.data["chapters"]
        self.put(L, 118, "Contents", "Roman", 37)
        n = sum(len(c["requirements"]) for c in chapters)
        self.put(R, 116, f"{len(chapters)} chapters   /   {n} requirements", "Sans", 10, GREY, True)
        self.put(L, 162, "CHAPTER", "Bold", 8, GREY)
        self.put(407, 162, "REQUIREMENTS", "Bold", 8, GREY)
        self.put(R, 162, "PAGE", "Bold", 8, GREY, True)
        y = 172
        rows = [(c["number"], c["title"], "chapter-"+c["number"], len(c["requirements"]))
                for c in chapters]
        if n:
            rows.append(("", "Requirement index", "index", 0))
        step = min(38, 510 / len(rows))
        check(step >= 22, "Contents requires another sheet")
        for num, title, dest, count in rows:
            self.rule(y, .66 if num else BLACK)
            base = y + step/2 + 4
            if num:
                self.put(L, base, num, "Mono", 11)
            size = min(13, 304 / width(title, "Roman", 1))
            check(size >= 10, f"Contents title too long: {title}")
            self.put(91, base, title, "Roman", size)
            if count:
                self.put(435, base, str(count), "Mono", 10)
            self.put(R, base, f"{self.targets[dest][0]+1:02d}", "Code", 10.5, right=True)
            self.link((L, y, R, y+step), dest)
            y += step
        self.rule(y)
        self.put(L, 722, "Citation", "Bold", 9)
        self.put(TEXT, 722, f"{self.data['title']}, {REVISION}, edition {VERSION}.", "Sans", 10)
        self.put(TEXT, 739, "Cite the edition and requirement ID together.", "Sans", 10, GREY)

    def index(self):
        groups = []
        for ch in self.data["chapters"]:
            if not ch["requirements"]:
                continue
            lines = [(L, 13, ch["number"]+"   "+ch["title"], "Bold", 10)]
            y = 29
            for req in ch["requirements"]:
                ident = req["id"]
                lines.append((L, y, ident, "Mono", 9.3))
                for line in wrap(req["title"], "Sans", 10, R-TEXT-38):
                    lines.append((TEXT, y, line, "Sans", 10))
                    y += 14
            groups.append(Block(y, lines))
        if not groups:
            return
        for i, blocks in enumerate(paginate(groups, BOTTOM-140)):
            self.new(self.data["title"])
            if not i:
                self.anchor("index", "Requirement index")
            self.put(L, 113, "Requirement index", "Roman", 30)
            self.put(R, 112, "PAGE", "Bold", 8, GREY, True)
            y = 138
            scale = min(1.2, (BOTTOM-y)/sum(b.height for b in blocks))
            for group in blocks:
                self.rule(y)
                for x, dy, s, face, size in group.lines:
                    dy *= scale
                    self.put(x, y+dy, s, face, size)
                    if face == "Mono":
                        self.put(R, y+dy, f"{self.targets[s][0]+1:02d}", "Code", 9.5, right=True)
                        self.link((L, y+dy-10, R, y+dy+4), s)
                y += group.height * scale

    def standard(self):
        self.cover()
        contents_page = self.new(self.data["title"])
        self.anchor("contents", "Contents")
        for ch in self.data["chapters"]:
            self.chapter(ch)
        self.index()
        self.page = self.doc[contents_page]
        self.contents()
        self.headers()
        return self.finish(self.data["title"])

    def brief(self):
        # Editorial précis for this edition. Use the source for class names and order.
        duties = {
            "K1": "Hold a safe conversation and check claims before using the answer.",
            "K2": "Produce verified work that others can trace back to supplied files.",
            "K3": "Retrieve live information within agreed limits and check how current it is.",
            "K4": "Supervise an agent and obtain approval before each consequential action.",
            "K5": "Delegate a finite job and enforce its limits across every agent involved.",
            "K6": "Oversee ongoing operations, including adaptation and recovery.",
        }
        self.new()
        self.signature(35, 110)
        self.put(R, 53, "EXECUTIVE SUMMARY", "Bold", 9, right=True)
        self.rule(78, BLACK, .9)
        self.put(L, 126, self.data["title"], "Roman", 39)
        self.put(L, 153, REVISION, "Bold", 10)
        self.put(TEXT, 153, self.status, "Sans", 10, GREY)
        self.put(R, 153, self.dated, "Sans", 10, GREY, True)

        lead = ("Kestrel proposes a way to assess people who operate AI systems. "
                "Each class describes a responsibility a person can demonstrate. "
                "The access owner decides separately what that person may do.")
        y = 194
        for line in wrap(lead, "Roman", 15.5, R-L):
            self.put(L, y, line, "Roman", 15.5)
            y += 19
        y += 15
        self.put(L, y, "Class", "Bold", 10)
        self.put(207, y, "Responsibility assessed", "Bold", 10)
        y += 10
        for chapter in self.data["chapters"]:
            code, _, name = chapter["title"].partition(" ")
            if not re.fullmatch(r"K\d+", code):
                continue
            self.rule(y)
            self.put(L, y+19, code, "Code", 10.5)
            self.put(L+28, y+19, name, "Bold", 10.3)
            lines = wrap(duties[code], "Sans", 10, R-207)
            for i, line in enumerate(lines):
                self.put(207, y+19+i*13, line, "Sans", 10)
            y += 31 + (len(lines)-1)*13
        self.rule(y, BLACK, .85)
        y += 27
        for label, body in [
            ("Class selection",
             "Match the class to the work. A person who retrieves live records and approves "
             "an order may need both K3 and K4. Each class requires its own assessment."),
            ("Assessment",
             "The assessor observes routine work, an unexpected change and a justified stop. "
             "A pass requires evidence that the operator met every common duty and each class "
             "requirement. Candidates fail if they leave a duty unmet or commit a critical failure. "
             "Otherwise, a gap in observation makes the result inconclusive."),
            ("Access",
             "Before granting access, the responsible person or organization checks the "
             "operator’s identity and the scope and status of each required class. Permissions "
             "cover only the task and end when eligibility lapses."),
            ("Public review",
             "This private proposal is open for review. Draft trials grant no qualification "
             "and cannot establish eligibility for live work. The full draft sets out the "
             "evidence, oversight and appeal procedures."),
        ]:
            self.put(L, y, label, "Bold", 10)
            for line in wrap(body, "Roman", 12, R-TEXT):
                self.put(TEXT, y, line, "Roman", 12)
                y += 15.3
            y += 14
        check(y <= 740, "Summary exceeds the page area")
        self.rule(733)
        self.urls(756)
        self.put(L, 803, "Executive summary", "Bold", 9)
        self.put(TEXT+12, 803, "Informative", "Sans", 9, GREY)
        self.put(R, 803, "01 / 01", "Code", 10, right=True)
        return self.finish(self.data["title"] + " | Executive summary")

    def finish(self, title):
        doc = self.doc
        stamp = self.date.strftime("D:%Y%m%d000000Z")
        doc.set_metadata(dict(title=title, subject=f"{REVISION} | {self.status}",
                              creationDate=stamp, modDate=stamp))
        cat = doc.pdf_catalog()
        doc.xref_set_key(cat, "Lang", "(en)")
        doc.xref_set_key(cat, "ViewerPreferences", "<</DisplayDocTitle true>>")
        if self.outline:
            doc.set_toc(self.outline, collapse=1)
            # PDF named destinations also work in #nameddest=KOS-... references.
            names = []
            for key, (page, y) in sorted(self.targets.items()):
                names.append(f"{pdf.get_pdf_str(key)} [{doc.page_xref(page)} 0 R /XYZ 0 {H-y:.2f} null]")
            doc.xref_set_key(cat, "Names", "<</Dests <</Names [" + " ".join(names) + "]>>>>")
        pdf.TOOLS.set_annot_stem("KOS")
        for source, rect, dest in self.links:
            if dest in (CANONICAL, REPOSITORY):
                action = dict(kind=pdf.LINK_URI, uri=dest)
            else:
                page, y = self.targets[dest]
                action = dict(kind=pdf.LINK_GOTO, page=page, to=pdf.Point(0, y))
            doc[source].insert_link({"from": rect, **action})
        result = doc.tobytes(garbage=4, deflate=True, no_new_id=True, use_objstms=1)
        doc.close()
        self.logo.close()
        self.verify(result)
        return result

    def verify(self, result):
        """Reopen the actual bytes and verify references, legibility and source coverage."""
        with pdf.open("pdf", result) as doc:
            check(len(doc) == len(self.pages) and not doc.is_repaired, "Invalid page tree")
            names = doc.resolve_names()
            check(len(doc.get_toc()) == len(self.outline), "Missing bookmarks")
            for key, (page, y) in self.targets.items():
                check(names[key]["page"] == page and abs(names[key]["to"][1] - (H-y)) < .1,
                      f"Wrong destination: {key}")
            texts, links = [], []
            for page in doc:
                texts.append(" ".join(page.get_text().split()))
                page_links = page.get_links()
                links.extend(page_links)
                expected = [dest for source, _, dest in self.links if source == page.number]
                check(len(page_links) == len(expected), f"Link count on page {page.number+1}")
                for actual, dest in zip(page_links, expected):
                    if dest in self.targets:
                        target, y = self.targets[dest]
                        check(actual["page"] == target and abs(actual["to"].y-y) < .1,
                              f"Wrong link to {dest}")
                    else:
                        check(actual.get("uri") == dest, f"Wrong address for {dest}")
                for w in page.get_text("words"):
                    check(pdf.Rect(L-3, 22, R+3, H-22).contains(pdf.Rect(w[:4])),
                          f"Margin violation on page {page.number+1}: {w[4]}")
                check(not page.get_images(), "Unexpected raster artwork")
                check(all(f[1] != "n/a" for f in page.get_fonts()), "Unembedded font")
            check(len(links) == len(self.links), "Missing links")
            check({l.get("uri") for l in links if "uri" in l} == {CANONICAL, REPOSITORY},
                  "Unexpected public links")
            check(all(l["kind"] == pdf.LINK_URI or 0 <= l["page"] < len(doc) for l in links),
                  "Broken page link")
            if self.outline:
                for ch in self.data["chapters"]:
                    first = names["chapter-" + ch["number"]]["page"]
                    check(ch["title"] in texts[first], f"Missing heading for {ch['number']}")
                    for p in ch["intro"]:
                        check(any(" ".join(p.split()) in t for t in texts),
                              f"Missing text in chapter {ch['number']}")
                    for req in ch["requirements"]:
                        t = texts[names[req["id"]]["page"]]
                        for k in ("id", "title", "rule", "evidence", "failure"):
                            check(" ".join(req[k].split()) in t, f"Missing {req['id']} {k}")
            else:
                check(len(doc) == 1, "Expected one summary page")


def main():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    check((data["title"], data["edition"], data["date"], data["status"]) ==
          ("Kestrel Operator Standard", VERSION, "2026-12-22", "Public draft"),
          "Review the edition and executive copy before changing the publication metadata")
    standard = Book(data).standard()
    brief = Book(data).brief()
    for stem, content in [("kos", standard), ("kos-brief", brief)]:
        path = DIST / f"{stem}-{VERSION}.pdf"
        path.write_bytes(content)
        with pdf.open(path) as doc:
            print(f"{path.name} | {len(doc)} pages | {len(doc.get_toc())} bookmarks | "
                  f"{sum(len(p.get_links()) for p in doc)} links | verified")


if __name__ == "__main__":
    main()
