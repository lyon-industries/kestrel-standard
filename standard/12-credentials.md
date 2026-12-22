# Credential lifecycle

A credential can carry several class results. Each has its own scope, date and status. A reference number locates a record. Anyone can copy a number. The relying party must bind the record to the person before relying on it.

The proposed validity limits below are review intervals for testing in pilots. They are design choices, not measured rates of skill decay. All timestamps use UTC. An interval includes its start and excludes its end. A month or year ends on the corresponding calendar date, using the last day of that month when the day does not exist. Deadlines expressed in days use calendar days.

## KOS-CR.01 Bind a result to its evidence

The issuer shall issue a class result only after a documented pass. It shall record a unique reference, issuer, holder binding, class, edition, assessment scope and date, decision reference, validity interval, status and authoritative status source. It shall retain a traceable link to the assessment decision.

**Evidence.** A sample result reconciles with one candidate, one assessment decision and one version of every requirement tested.

**Critical failure.** An entry is issued for another person, an incomplete attempt or a capability outside the evidence.

## KOS-CR.02 Minimize public disclosure

The issuer shall carry the draft trial designation in every representation and status response for a trial. It shall provide a free status check and a way to verify the holder with the holder’s participation. It shall expose only the fields needed for the declared purpose, prevent bulk discovery through predictable references and keep personal details, grades, investigation records and private evidence out of anonymous status responses.

**Evidence.** Anonymous and authorized lookups return different field sets. A public check can establish the class, edition, dates, trial designation and status without revealing personal contact details or underlying records.

**Critical failure.** A public reference alone exposes a private assessment record or permits a search of identifiable holders without authorization.

## KOS-CR.03 Determine current status

The issuer shall apply the following precedence to each result at the time of checking. Consider only decisions still in force after corrections and appeals. A current revocation overrides all other states. At or after the end instant the result is expired. Before its start it is pending. An in-force hold makes it suspended. Only the remainder is active. A missing, unreachable or untrusted record yields an indeterminate check.

**Evidence.** Tests cover both time boundaries, conflicting states, missing records, unavailable status and a credential with one active and one expired class.

**Critical failure.** A check presents a non-active or indeterminate class as eligible because another class is active or a previous lookup succeeded.

## KOS-CR.04 Limit validity and reassess

The issuer shall set expiry no later than 24 months after the oldest performance credited for K1 and K2, 18 months for K3 and 12 months for K4 through K6. It shall require current evidence against every applicable requirement for renewal and preserve the original interval and edition.

**Evidence.** Renewal records show a fresh assessment and an independently computed end instant. Billing, course completion and publication of a new edition leave existing dates unchanged.

**Critical failure.** Payment extends a qualification, cancellation alone invalidates earned competence or an earlier result is silently reclassified.

## KOS-CR.05 Suspend, revoke and restore

The issuer shall suspend reliance promptly when credible evidence calls a result into material doubt. It shall record the grounds, inform the holder, appoint an independent reviewer and decide within 30 days whether to restore, correct or revoke the result. It shall provide the appeal route in chapter 14 and notify authorized subscribers of each change.

**Evidence.** A dated history links the inquiry, notice, decision, review and distribution of the new status. An overturned revocation remains traceable. The issuer recomputes status using original dates and other holds. A successful appeal creates an explicit corrective entry.

**Critical failure.** A material hold is hidden, a provisional suspicion is treated as final proof or the issuer restores an expired result as active.

## KOS-CR.06 Preserve an authentic verification path

The issuer shall document how to verify the issuing authority, record integrity, applicable edition and current status. It shall publish a procedure for interrupted service, issuer changes and invalidated evidence, with a means to reject obsolete records and reconcile outstanding changes after restoration.

**Evidence.** A verifier distinguishes an authentic but outdated copy from current status, and an outage exercise restores the authoritative record without losing a revocation.

**Critical failure.** A stale copy or an unverified replacement source is accepted as current solely because it resembles an official record.
