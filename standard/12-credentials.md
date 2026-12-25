# Credential lifecycle

This clause governs how issuers create, expose, evaluate, renew, suspend, revoke, restore, and authenticate credentials carrying one or more class qualifications. Each class entry on a credential carries its own edition, scope, validity interval, and status.

A credential identifier locates a record and does not by itself establish holder identity; relying parties bind the record to the presenting individual under Clause 13. The validity intervals specified in KOS-CR.04 are provisional governance review limits subject to empirical evaluation during public consultation.

> NOTE: All validity arithmetic uses UTC ISO 8601 timestamps, half-open intervals [valid_from, valid_until), and month-end clamping as defined in Front Matter conventions.

## KOS-CR.01 Binding of issued class results to documented evidence

The issuer shall issue a class qualification result solely following a documented pass decision, recording all mandatory credential fields and retaining an unbroken traceable link to the underlying assessment decision.

- (a) The issuer shall issue a class entry only after a finalized pass decision under KOS-AS.06.
- (b) Each issued class entry shall record a unique non-predictable reference, issuer identifier, holder binding, assessed class, standard edition, operating-context scope, UTC assessment date, decision reference, half-open validity interval [valid_from, valid_until), current status, and authoritative status source.
- (c) The issuer shall maintain an auditable linkage connecting the credential entry to the retained assessment decision and rubric versions under KOS-IN.06.

**Verification criteria.** Audit sampling reconciles each issued class entry to exactly one verified candidate, one finalized pass decision, and the specific edition and requirement versions assessed.

**Critical failure.** A class entry is issued to the wrong individual, generated from an incomplete or non-passing attempt, or claims a class or scope unsupported by the assessment record.

*References:* 2.21, 2.22, KOS-SC.01, KOS-AS.06, KOS-IN.06

## KOS-CR.02 Minimization of public status disclosure and anti-enumeration

The issuer shall provide a fee-free status check and a holder-participating identity-binding verification procedure, carry the draft trial designation on every trial representation, prevent bulk enumeration, and exclude personal contact details, grades, investigations, and raw evidence from anonymous responses.

- (a) Every representation and status response for a draft trial result shall explicitly carry the draft trial designation.
- (b) The issuer shall provide a no-charge status endpoint and a holder-consenting verification method enabling relying parties to confirm holder binding.
- (c) Anonymous status lookups shall return only minimum fields required for verification (class, edition, scope, validity interval, trial flag, and status) and shall exclude personal contact details, numerical scores, disciplinary or investigation histories, and raw assessment evidence.
- (d) Credential references shall carry sufficient entropy or rate controls to prevent sequential or bulk discovery of identifiable holders.

**Verification criteria.** API and UI inspection verifies distinct response schemas for anonymous versus authorized queries, confirms presence of trial flags on draft results, verifies non-enumerable identifiers, and confirms absence of private records in public responses.

**Critical failure.** An anonymous status lookup exposes personal contact details, raw assessment records, or free-text administrative revocation reasons, or allows bulk enumeration of identifiable holders.

*References:* 2.28, KOS-SC.01, KOS-RP.02

## KOS-CR.03 Deterministic credential status evaluation

The issuer shall evaluate the current status of each class result independently at the check instant t (UTC) using only decisions currently in force after finalized corrections and appeals, applying strict deterministic precedence from indeterminate through active.

- (a) indeterminate: the issuer shall return indeterminate if the record is missing, unreachable, corrupted, or fails authenticity or integrity verification against the authoritative status source;
- (b) revoked: otherwise, the issuer shall return revoked if an in-force revocation applies to the class result;
- (c) expired: otherwise, the issuer shall return expired if t >= valid_until (applying the half-open interval [valid_from, valid_until));
- (d) pending: otherwise, the issuer shall return pending if t < valid_from;
- (e) suspended: otherwise, the issuer shall return suspended if an in-force suspension hold applies to the class result;
- (f) active: otherwise, the issuer shall return active when none of conditions (a) through (e) apply.

**Verification criteria.** Automated verification test suites exercise exact interval-limit instants (t = valid_from - 1s, t = valid_from, t = valid_until - 1s, t = valid_until), overlapping revocation and suspension states, corrupted signatures, unreachable sources, and multi-class credentials holding both active and non-active classes.

**Critical failure.** A verification check evaluates a revoked, expired, pending, suspended, or indeterminate class as active because another class on the same credential is active, a cached lookup succeeded previously, or inclusive end-instant arithmetic granted an unauthorized extra day.

*Example (Informative):* Example: A credential holding K1 with valid_until = 2027-06-01T00:00:00Z and K2 with valid_until = 2028-06-01T00:00:00Z returns expired for K1 and active for K2 at check instant t = 2027-06-01T00:00:00Z.

*References:* 2.29, 2.31, KOS-CR.05, KOS-RP.02

## KOS-CR.04 Maximum validity intervals and reassessment for renewal

The issuer shall cap each class validity interval by class risk tier measured from the oldest credited assessment performance, require fresh full assessment for renewal, and isolate earned qualification validity from commercial billing events or new edition publications.

- (a) The issuer shall set valid_until no later than 24 months after the oldest credited performance date for K1 and K2, 18 months for K3, and 12 months for K4 through K6.
- (b) For renewal, the issuer shall require current observed evidence against every requirement of the class and common duties, computing an independent new validity interval.
- (c) The issuer shall preserve the original edition identifier and validity interval of existing results; subscription renewal, payment cancellation, course completion, organizational seat removal, or publication of a newer standard edition shall not extend, revoke, or silently reclassify an earned qualification.

**Verification criteria.** Lifecycle records demonstrate independent date calculation from oldest credited performance dates, full fresh reassessment upon renewal, and invariance of existing validity intervals across billing changes, seat removals, and new edition releases.

**Critical failure.** Payment extends a validity interval without reassessment, commercial cancellation or employer seat removal revokes an earned qualification, or an earlier edition result is silently relabeled under a newer edition.

*References:* 2.29, KOS-SC.03, KOS-AS.09

## KOS-CR.05 Suspension, revocation, restoration, and status recomputation

The issuer shall suspend reliance without undue delay and within 24 hours of recording credible grounds that place a class result in material doubt, conduct an independent review within 30 calendar days, provide the appeal route under Clause 14, notify authorized subscribers of every status change, and recompute restored status deterministically under KOS-CR.03.

- (a) Upon recording credible evidence raising material doubt about a result, the issuer shall place the affected class result in suspended status without undue delay and within 24 hours, recording the grounds and notifying the holder.
- (b) The issuer shall appoint an independent reviewer and issue a reasoned decision within 30 calendar days whether to lift the suspension, correct the record, or revoke the result, providing access to the Clause 14 appeal procedure.
- (c) Upon lifting a suspension or overturning a revocation on appeal, the issuer shall record an explicit corrective entry while preserving prior history and shall recompute current status strictly under KOS-CR.03 using the original validity interval and any other in-force holds.
- (d) The issuer shall notify authorized status subscribers of every suspension, revocation, correction, and restoration event.

**Verification criteria.** An append-only status history links recorded grounds, suspension timestamp within 24 hours, holder notice, independent review decision within 30 calendar days, corrective entry upon overturned revocation, recomputed status check against original dates, and subscriber notifications.

**Critical failure.** A material hold is concealed beyond 24 hours, an unverified suspicion is treated as final revocation without review, a revocation history entry is erased, or lifting a hold restores an already-expired class result as active.

*References:* 2.26, 2.30, KOS-CR.03, chapter-14

## KOS-CR.06 Authentic verification path and service-continuity procedures

The issuer shall publish verifiable procedures for authenticating the issuing authority, validating record integrity, confirming edition, and querying current status, together with operational procedures for verification outages, key or issuer transitions, rejection of obsolete artifacts, and post-outage reconciliation.

**Verification criteria.** Published cryptographic key discovery, signature verification specifications, outage runbooks, and failover drills confirm that verifiers distinguish authentic stale artifacts from live authoritative status and retain all revocations across service recovery.

**Critical failure.** A stale snapshot or unauthenticated mirror is accepted as authoritative current status solely because it resembles a valid credential, or an outage recovery drops a previously recorded revocation.

*References:* KOS-CR.03, KOS-RP.02, KOS-RP.06
