# Scope and conformance

## Foreword (Informative)

The Kestrel Operator Standard (KOS) is a private technical specification maintained by Kestrel, operated by LYON INDUSTRIES (ENK, Org. nr. 924 572 795). This document is Revision 1, Public draft 1.0-draft.1, dated 2026-12-22.

This draft is published for public technical review and pilot evaluation. Initial public consultation closes on 28 February 2027, 23:59 UTC (2027-02-28T23:59:59Z); subsequent technical comments remain open for future revisions. Governance procedures, amendment proposals, design rationale, and publication rights are published in the canonical repository.

No independent ratification body has endorsed this draft, and Kestrel claims no statutory recognition, governmental accreditation, or equivalence to regulatory compliance schemes. Publication of this draft issues and recognizes no qualification or credential. Any assessment conducted against edition 1.0-draft.1 produces a draft trial result only and is excluded from production eligibility decisions.

This specification separates operator competence (Clauses 03 through 09), assessment and credential assurance (Clauses 01, 10, 11, 12, and 14), and organizational classification and authorization reliance (Clauses 02 and 13). Each of the six operator classes (K1 through K6) is assessed independently and confers no other class qualification.

## Verbal forms (Normative)

- **shall**: Indicates a mandatory requirement strictly to be followed to claim conformity with this standard. No deviation is permitted.
- **shall not**: Indicates a strict prohibition. Any conduct or omission violating a prohibition constitutes a non-conformity.
- **should**: Indicates a recommendation among several possibilities, one being particularly suitable without excluding others.
- **should not**: Indicates a deprecated or discouraged course of action that is not strictly prohibited.
- **may**: Indicates a course of action permissible within the limits of this standard.
- **can**: Indicates a statement of possibility or capability, whether material, physical, or causal.

## Normative conventions

- Normative and informative elements: Numbered requirements (rule, subclauses, verification criteria, and critical failure conditions), Clause 02 terminological entries, and these interpretation conventions are normative. The Foreword, chapter introductory text, notes, examples, and Annex A (Informative Crosswalk) are informative.
- Time representation and half-open intervals: All timestamps, effective instants, and validity limits use Coordinated Universal Time (UTC) formatted per ISO 8601. Every validity interval is half-open [start, end): the start instant is inclusive and the end instant is exclusive (start <= t < end).
- Calendar days and month-end clamping: Deadlines stated in calendar days count whole UTC calendar days starting on the UTC calendar day immediately following the triggering event. Intervals stated in calendar months end on the corresponding numerical day of the target month at the same UTC time of day; where that calendar day does not exist in the target month, the interval ends on the last calendar day of that month.
- Equivalence of verification records: Verification criteria specify the objective facts an assessor or auditor establishes to verify conformity. Equivalent records are acceptable where they independently establish the same facts with comparable integrity, provenance, and traceability.
- Critical failures and failure attribution: A critical failure by an operator defeats the affected requirement and determines the attempt outcome as fail regardless of whether actual harm occurred. Listed critical failure conditions are non-exhaustive disqualifying triggers. An assessor attributes candidate failure strictly to the candidate's own demonstrated conduct; a control or process defect by an assessor, issuer, or third party requires containment and review and does not count against the candidate.
- Citation syntax: Conformity claims, policy mappings, and audit references cite the edition identifier and requirement identifier together, for example: KOS 1.0-draft.1, KOS-K5.04 (or KOS 1.0-draft.1, Clause 12 for a chapter-level reference).
- Private-standard limits and draft trial exclusion: This document is a private technical standard. It confers no statutory authority, regulatory approval, professional license, or permission to operate any system. Results produced under 1.0-draft.1 are draft trial results and are excluded from production eligibility decisions.

## Normative references

- **ISO 8601-1:2019**, *Date and time: Representations for information interchange, Part 1: Basic rules*: Normative reference for UTC timestamp encoding, date arithmetic, and half-open validity intervals.
- **ISO/IEC Directives, Part 2**, *Principles and rules for the structure and drafting of ISO and IEC documents*: Normative drafting reference for verbal forms (shall, shall not, should, should not, may, can) and separation of normative and informative elements.
- **ISO 10241-1:2011**, *Terminological entries in standards, Part 1: General requirements and examples of presentation*: Normative drafting reference for numbered concept definitions in Clause 02.
- **IETF RFC 2119**, *Key words for use in RFCs to Indicate Requirement Levels*: Informative alignment reference mapping requirement keywords to ISO verbal forms.
- **WCAG 2.1 (Level AA)**, *Web Content Accessibility Guidelines (WCAG) 2.1, W3C Recommendation*: Reference benchmark for accessible written notices, appeal channels, and tagged digital publications.

## Scope

This standard specifies observable competence requirements for individuals who operate AI systems, conformity assessment and credential lifecycle rules for issuers and assessors, and verification and authorization requirements for relying parties.

This standard is applicable to individuals, employers, service providers, and public bodies operating conversational tools, local models, connected data services, software agents, and persistent autonomous systems across digital or physical interfaces.

This standard does not certify AI models, software products, organizations, or the safety of any specific deployment. It confers no statutory authority, professional license, regulatory approval, or authorization to operate a system. Applicable law, statutory duties, domain qualifications, and site-specific controls remain in full effect.

> NOTE 1: During public consultation on edition 1.0-draft.1, all assessment outputs are draft trial results (2.28) and are excluded from production eligibility decisions.

> NOTE 2: Interpretation conventions for verbal forms, UTC half-open intervals, calendar days, and failure attribution are specified in the Front Matter.

## KOS-SC.01 Declaration of qualification claims

The issuer shall explicitly declare the edition, assessed class, holder identity, operating context, assessment date, qualification decision, and scope limits of every qualification claim. During public consultation, the issuer shall label every result as a draft trial result and exclude it from production eligibility decisions.

- (a) The issuer shall record the exact standard edition identifier, assessed class (K1 through K6), bound individual, operating context, UTC assessment date, qualification outcome, and explicit scope limits on each claim.
- (b) The issuer shall formulate every scope declaration in terms of assessed operator responsibilities rather than vendor or product names.
- (c) For any assessment performed against a consultation draft edition, the issuer shall carry the draft trial result designation on every representation and shall not represent the result as establishing production eligibility.

**Verification criteria.** An issued claim record and its public representation contain all required declaration fields, express scope independently of product names, and carry the draft trial designation wherever the cited edition is a public draft.

**Critical failure.** A draft trial result is presented as a ratified qualification, a license to operate a specific system, or proof of statutory compliance; or a claim omits edition, class, decision, or scope limits.

*References:* 2.21, 2.28, KOS-CR.01, KOS-CR.02

## KOS-SC.02 Role-based applicability of requirements

Each entity claiming conformity with this standard shall apply every normative clause assigned to its role, and any entity performing multiple roles shall satisfy the cumulative obligations of each role.

- (a) The issuer shall require demonstration of all common operator duties (Clause 03) and every requirement of each claimed class (Clauses 04 through 09) before issuing a qualification.
- (b) The issuer shall apply Clauses 01, 10, 11, 12, and 14 to its own assessment processes, credentials, appeals, and assessors.
- (c) A relying party shall apply Clauses 02 and 13 prior to relying on any qualification or credential for an authorization decision.
- (d) Where a single individual or organization acts in more than one role, that entity shall fulfill every duty applicable to each role performed without self-exemption.

**Verification criteria.** An applicability matrix maps each normative requirement to the responsible role, verification evidence, and conformity determination, leaving any unavailable evidence explicitly marked unresolved.

**Critical failure.** A mandatory requirement is waived or bypassed on the basis of candidate seniority, private system ownership, prior vendor approval, or combined organizational roles.

*References:* chapter-02, chapter-03, chapter-10, chapter-13

## KOS-SC.03 Independence of class outcomes

The issuer shall evaluate and record a separate qualification outcome for each class and shall not infer a pass in any class from another class, course completion, payment, or job title.

- (a) The issuer shall record each class outcome independently with its own assessment date, findings, and validity interval.
- (b) The issuer may reuse observed performance evidence across classes only where an assessor maps each reused observation to the target requirement under equivalent assessment conditions.
- (c) The issuer shall not grant, extend, or infer a pass in any class based on qualification in a higher or lower class, training attendance, subscription status, or organizational role.

**Verification criteria.** Assessment and credential records separate each assessed class from unassessed classes and include an explicit requirement-level equivalence mapping for any reused observation.

**Critical failure.** A qualification in one class automatically generates or renews a qualification in another class, or a pass is inferred from training completion, payment, or employment title.

*References:* 2.20, KOS-AS.01, KOS-CR.04
