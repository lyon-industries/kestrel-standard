# Contributing to KOS

Read the [governance process](GOVERNANCE.md) before proposing a substantive amendment. Use a fictional or properly sanitized example. Never submit personal records, company secrets, live examination tasks, keys or private incident evidence. Public issues and patches are visible to everyone.

## Report a problem

Use [the amendment form](https://github.com/lyon-industries/kestrel-standard/issues/new?template=amendment.yml). Identify the edition, clause, actor and observed problem. Suggest wording and a test case that would distinguish the old rule from the new one. For a general comment use the chapter number or whole draft. Readers without GitHub accounts may use [the feedback form](https://kestrel.lyon-industries.no/standard/feedback).

## Submit a patch

Fork this repository and use one branch per proposal. For a substantive change, open an issue before submitting the patch. For a typo, a direct pull request is welcome. Edit the Markdown in `standard/`. Keep the heading, mandatory duty, evidence and critical failure in separate paragraphs. Retain stable identifiers. Run `python3 tools/build.py` to check structure and inspect the generated change. Submit source changes only. The maintainer builds release files separately.

Explain who could be harmed, which legitimate use might be blocked and how the proposed rule can be tested. Declare material interests. Submit only work you can contribute and permit Kestrel to edit and publish as part of the standard. Read [the rights notice](NOTICE.md). Keep discussion focused on the text and evidence and respect the people involved.
