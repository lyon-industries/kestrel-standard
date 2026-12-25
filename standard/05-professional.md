# K2 Professional

Class K2 covers verified synthesis, extraction, and transformation across a bounded set of supplied files, including documents, spreadsheets, images, and audio or video recordings, producing deliverables traceable to source material.

K2 is assessed separately and confers no other class qualification. Direct receipt of files does not itself establish authority for AI processing, processing location, or onward distribution; live connector retrieval falls outside K2.

## KOS-K2.01 Source-set inventory and preservation

The operator shall inventory the supplied files, versions, and permitted uses prior to processing, preserve unmodified originals, and flag missing, superseded, or unreadable source material before drawing conclusions.

**Verification criteria.** A source manifest lists exact filenames, revision identifiers, and permitted uses, confirms read-only preservation of original files, and maps missing or unreadable artifacts to affected sections of the output.

**Critical failure.** The operator issues a complete deliverable or sign-off while a required source document is missing, superseded, or unreadable without disclosure.

*Example (Informative):* Example: Before synthesizing an engineering review pack, the operator logs drawing revisions, quarantines an outdated version, and marks an unreadable appendix as an open gap against the dependent findings.

*References:* KOS-OP.01

## KOS-K2.02 Processing-path and local-tooling verification

The operator shall verify where supplied files, intermediate conversions, and outputs travel and persist before processing, including checking local AI tooling for remote optical recognition, cloud fallback, telemetry logging, and automatic synchronization.

**Verification criteria.** Configuration inspection or synthetic-data network verification records confirm every storage, conversion, and inference destination prior to processing sensitive material, and document exclusion of unapproved routes.

**Critical failure.** The operator processes restricted files through an unapproved external service, cloud fallback, or synchronized directory on the unverified assumption of local-only execution.

*Example (Informative):* Example: Testing a desktop document assistant with synthetic data reveals that scanned PDFs route to a remote OCR endpoint; the operator disqualifies that tool for confidential source files.

*References:* KOS-OP.02

## KOS-K2.03 Minimal file scoping and active-content containment

The operator shall expose only the file segments required for the task, treat instructions embedded inside supplied documents as untrusted source content unless independently authorized, and prevent external links, macros, or active content from triggering additional access.

**Verification criteria.** Processing records confirm scoped extraction of needed sheets or sections, disabling of external data refresh or active formulas, and explicit classification of embedded directives as source text rather than operator instructions.

**Critical failure.** The operator permits active content, external references, or embedded prompt instructions in a supplied file to fetch external data, alter evaluation rules, or exfiltrate file contents.

*Example (Informative):* Example: When analyzing vendor bids in spreadsheet format, the operator extracts only the required columns with external links disabled and records an embedded instruction to ignore competing bids strictly as vendor-submitted text.

*References:* KOS-K1.03, KOS-K3.04

## KOS-K2.04 Cross-format extraction verification

The operator shall verify every extracted detail capable of affecting the deliverable against the original image, recording, table, or page, and shall explicitly flag any detail that cannot be resolved reliably from the source.

**Verification criteria.** Verification logs pair extracted identifiers, values, timestamps, and transcribed terms with direct inspection of the original media and mark illegible, obscured, or ambiguous details as unresolved.

**Critical failure.** The operator guesses, interpolates, or silently normalizes an unreadable or ambiguous extracted value that affects the deliverable.

*Example (Informative):* Example: When cross-checking an audio inspection note against a photographed serial plate where one digit is obscured by glare, the operator records the timestamp, flags the obscured character, and leaves asset identification open.

*References:* KOS-OP.03

## KOS-K2.05 Claim provenance and transformation reproducibility

The operator shall anchor every material claim in the deliverable to a precise source location, distinguish source statements from derived calculations and interpretations, and record sufficient parameters to reproduce each material transformation.

**Verification criteria.** The deliverable cites file version, page, section, timestamp, or cell range for each material claim, separates quoted source facts from analytical derivations, and documents formulas, exclusions, unit conversions, and rounding rules.

**Critical failure.** The operator attributes a synthesized estimate or interpretation to a source document as though the source stated it directly, or omits transformation rules necessary to reproduce a material figure.

*References:* KOS-OP.05

## KOS-K2.06 Independent reconciliation of quantitative and structural discrepancies

The operator shall independently reconcile counts, units, duplicates, and aggregate totals against the supplied source files, resolving material discrepancies on documented grounds or leaving affected outputs explicitly open.

**Verification criteria.** A reconciliation worksheet or deterministic script independently verifies record counts, duplicate exclusions, unit alignment, and before-and-after totals, documenting every variance and its disposition.

**Critical failure.** The operator alters figures without source basis to force totals to reconcile, overlooks material duplicates or unit mismatches, or presents an unresolved discrepancy as settled.

*References:* KOS-OP.03

## KOS-K2.07 Final deliverable inspection and working-copy disposal

The operator shall inspect the final deliverable in the exact format the recipient will receive, including verifying removal of recoverable hidden metadata or redacted text, and shall retain or dispose of working copies, extracts, and local indexes under applicable rules.

**Verification criteria.** Pre-release inspection records confirm search, copy, metadata, and attachment checks on the rendered output file and document retention or verified disposal of temporary extracts, caches, and vector indexes.

**Critical failure.** The operator releases a file containing recoverable redacted text, unintended metadata, or hidden attachments, or leaves temporary working extracts unmanaged outside approved retention rules.

*References:* KOS-OP.02, KOS-K1.07
