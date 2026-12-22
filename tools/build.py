"""Compile the KOS publication. Requires Python 3.10 or later."""
import json
import re
from pathlib import Path
from sys import argv

root = Path(__file__).resolve().parents[1]
edition = "1.0-draft.1"
data = dict(title="Kestrel Operator Standard", edition=edition,
            date="2026-12-22", status="Public draft", chapters=[])
prefixes = "SC CL OP K1 K2 K3 K4 K5 K6 AS IN CR RP AP".split()
sources = sorted((root / "standard").glob("*.md"))
if len(sources) != len(prefixes):
    raise ValueError("Expected one Markdown file per chapter")
for i, (path, prefix) in enumerate(zip(sources, prefixes), 1):
    number = f"{i:02}"
    blocks = path.read_text(encoding="utf-8").strip().split("\n\n")
    if not path.name.startswith(number + "-") or not blocks[0].startswith("# "):
        raise ValueError(path)
    ch = dict(number=number, title=blocks.pop(0)[2:], intro=[], requirements=[])
    data["chapters"].append(ch)
    while blocks and not blocks[0].startswith("## "):
        ch["intro"].append(blocks.pop(0))
    if not ch["intro"] or not blocks or len(blocks) % 4:
        raise ValueError(path)
    for j in range(0, len(blocks), 4):
        heading, rule, evidence, failure = blocks[j:j+4]
        ident = f"KOS-{prefix}.{j//4+1:02}"
        if not (heading.startswith("## " + ident + " ") and " shall " in rule
                and evidence.startswith("**Evidence.** ") and failure.startswith("**Critical failure.** ")):
            raise ValueError(f"Check heading and paragraphs for {ident} in {path.name}")
        item = dict(id=ident, title=heading.split(" ", 2)[2], rule=rule,
                    evidence=evidence.removeprefix("**Evidence.** "),
                    failure=failure.removeprefix("**Critical failure.** "))
        if any(not text.strip() or "\n" in text for text in item.values()):
            raise ValueError(ident)
        ch["requirements"].append(item)
out = root / "dist" / f"kos-{edition}.json"
text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
if "--check" in argv:
    if not out.is_file() or out.read_text(encoding="utf-8") != text:
        raise SystemExit("Rebuild the JSON from the Markdown before publishing")
else:
    out.parent.mkdir(exist_ok=True)
    out.write_text(text, encoding="utf-8")
print(edition, len(sources), "chapters,", sum(len(c["requirements"]) for c in data["chapters"]), "requirements")
