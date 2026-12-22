# Kestrel Operator Standard

**Revision 1 · Public draft 1.0-draft.1 · 22 December 2026**

What should a person demonstrate before an AI system acts on their behalf? Kestrel proposes six independently assessed operator classes, from checking an answer to overseeing a service that can diagnose and repair faults.

[Read and search the draft](https://kestrel.lyon-industries.no/standard/1.0-draft.1) · [Executive summary](dist/kos-brief-1.0-draft.1.pdf) · [Full PDF](dist/kos-1.0-draft.1.pdf) · [JSON](dist/kos-1.0-draft.1.json)

This is a private proposal open to public scrutiny. Trial results cannot establish eligibility for live work. Kestrel maintains the text and the issuing rules. Each access owner decides what to authorize. No statutory or independent recognition is claimed.

## Read the requirements

Start with [scope](standard/01-scope.md), [terms and classification](standard/02-classification.md) and [common duties](standard/03-common-duties.md). Each numbered clause sets a duty, the evidence needed and a critical failure. A pass in one class implies no other pass.

| Class | What changes for the operator |
| --- | --- |
| [K1 Foundation](standard/04-foundation.md) | Evaluate advice and keep sensitive information out of the conversation. |
| [K2 Professional](standard/05-professional.md) | Verify a deliverable against supplied files. |
| [K3 Connected](standard/06-connected.md) | Control live retrieval and trace the information used. |
| [K4 Agentic](standard/07-agentic.md) | Review the exact effect of each consequential action before it happens. |
| [K5 Autonomous](standard/08-autonomous.md) | Bound a delegated job and enforce limits across agents. |
| [K6 Advanced Autonomy](standard/09-advanced-autonomy.md) | Supervise standing authority, adaptation, recovery and handover. |

Read [assessment](standard/10-assessment.md), [integrity](standard/11-integrity.md), [credential lifecycle](standard/12-credentials.md), [authorization](standard/13-reliance.md) and [appeals](standard/14-appeals.md) for the decision process.

## Participate

[Propose an amendment](https://github.com/lyon-industries/kestrel-standard/issues/new?template=amendment.yml), [submit a pull request](CONTRIBUTING.md) or [comment without a GitHub account](https://kestrel.lyon-industries.no/standard/feedback). We especially welcome counterexamples where a dangerous result would pass, a safe operator would fail or the proposed evidence would be impractical to collect.

[Governance](GOVERNANCE.md) · [Proposal register](proposals/README.md) · [Design notes and sources](RATIONALE.md) · [Release history](CHANGELOG.md) · [Rights and attribution](NOTICE.md)

## Reproduce a publication

The ordered Markdown chapters are the source of record at each release tag. Cite the edition and the requirement together, for example [KOS 1.0-draft.1, KOS-K5.04](https://kestrel.lyon-industries.no/standard/1.0-draft.1#KOS-K5.04). The working branch can advance between editions. Use the [tagged text](https://github.com/lyon-industries/kestrel-standard/tree/v1.0-draft.1) to reproduce this draft.

Run the following from the repository root with Python 3.10 or later in an isolated environment. The JSON build requires only the standard library. The PDF build uses PyMuPDF. The executive summary is an informative editorial synopsis in the PDF builder.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -m pip install PyMuPDF==1.27.2.2
python3 tools/build_pdf.py
```

The JSON represents requirements for readers and integrations. It does not compute eligibility or contain candidate records. Use the checksums in the release to verify downloaded files. A local PDF build may differ in binary metadata.
