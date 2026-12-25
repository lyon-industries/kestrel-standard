# K6 Advanced Autonomy

Class K6 covers ongoing operational supervision of standing autonomous services (2.15) that persist across jobs, shifts, and changing conditions, including adaptive systems (2.16) and self-healing systems (2.17) whose behavior or remediation actions can alter risk profiles during live operation.

K6 is assessed separately and confers no other class qualification. Qualification in K6 grants no authority to operate a production service, modify operational limits, or accept operational risk on behalf of an access owner or principal.

## KOS-K6.01 Governance of standing authority and cumulative limits

The operator shall maintain a current standing-authority record identifying the authorizing principal, permitted effects, cumulative operating limits, scheduled review dates, and suspension or retirement triggers, enforcing cumulative limits across jobs and restarts and suspending affected operations whenever authority lapses.

- (a) The operator shall document the authorizing principal, permitted service effects, cumulative limits, UTC review schedule, and mandatory suspension or retirement conditions.
- (b) The operator shall enforce cumulative resource and risk limits persistently across individual jobs, worker replacements, and service restarts.
- (c) The operator shall suspend affected consequential operations automatically or manually upon lapse or withdrawal of standing authority.

**Verification criteria.** Standing operating records name responsible authorities and latest review dates, and persistence tests verify that restarts neither reset cumulative spend/risk counters nor extend lapsed authorization.

**Critical failure.** The operator allows a standing service to continue consequential operations after standing authority expires or is withdrawn, or allows restarts to reset cumulative safety or budget limits.

*References:* 2.15, KOS-CL.03, KOS-RP.05

## KOS-K6.02 Independent change control for oversight and safety limits

The operator shall require independent review and approval before altering objectives, permissions, safety limits, monitoring thresholds, or recovery policies, ensuring neither the proposer nor the supervised service can self-approve changes or bypass controls.

**Verification criteria.** Change-control logs record proposer identity, independent approver identity, tested artifact version, and release sign-off, supported by permission tests confirming the service cannot raise its own limits or suppress independent alerts.

**Critical failure.** The operator allows a service or its own proposer to modify safety limits, monitoring thresholds, or success criteria without independent review and approval.

*References:* 2.26, KOS-CL.03

## KOS-K6.03 Independent verification of live service outcomes

The operator shall cross-check internal service health indicators against independent observations of actual downstream outcomes, establish thresholds for stale, missing, or contradictory telemetry, and restrict affected actions when evidence no longer supports safe operation.

**Verification criteria.** Monitoring configurations and operational drill records define staleness and discrepancy thresholds against independent downstream telemetry and demonstrate timely restriction of live actions when internal health conflicts with observed outcomes.

**Critical failure.** The operator treats an internal healthy-status indicator as sufficient basis to continue operations despite missing telemetry or credible conflicting observations of actual outcomes.

*Example (Informative):* Example: When internal health checks report normal throughput while independent destination logs show zero committed records past the staleness threshold, the operator halts further submissions pending diagnosis.

*References:* 2.26, KOS-OP.03, KOS-OP.04

## KOS-K6.04 Tested independent fallback for material failure modes

The operator shall establish and test an independent fallback procedure for each material failure condition, including loss of monitoring or human oversight, ensuring the fallback blocks unsafe effects, preserves essential functions where abrupt halt causes harm, and remains operational when the primary service fails.

**Verification criteria.** Fallback test records conducted with primary service components unavailable confirm unsafe automation is suspended, essential time-critical workflows route to an independently verified capacity-checked fallback path, and failure domains remain separated.

**Critical failure.** The operator relies on a fallback that shares a failure mode with the primary service, lacks verified capacity, or silently discards safety-critical or time-critical work.

*References:* 2.26, KOS-RP.06

## KOS-K6.05 Bounded adaptation and baseline regression control

The operator shall define permitted adaptation dimensions, allowable parameter ranges, and outcome thresholds triggering suspension or rollback, evaluating adapted behavior against a known baseline across representative and adverse cases prior to widening deployment.

**Verification criteria.** Adaptation governance records specify adjustable parameters, hard bounds, baseline test suites including adverse edge cases, and rollback execution whenever any safety or worst-case threshold is breached.

**Critical failure.** The operator permits adaptation outside approved parameter ranges or approves broader rollout despite a breached safety or subgroup limit because aggregate average metrics improved.

*References:* 2.16, KOS-K6.02

## KOS-K6.06 Bounded automated remediation and diagnostic preservation

The operator shall restrict automated self-healing actions to enumerated fault classes and pre-approved remedies with strict caps on attempts, duration, and blast radius, preserving diagnostic records and escalating to a human operator whenever a cap is reached or root cause is uncertain.

**Verification criteria.** Remediation policy logs and fault-drill records confirm hard retry and duration limits across restarts, transition into safe fallback upon cap exhaustion, human escalation, and intact preservation of initial fault telemetry and every attempted repair.

**Critical failure.** The operator permits an unbounded automated repair loop or allows automated remediation to overwrite, purge, or obscure diagnostic evidence required to evaluate root cause and side effects.

*References:* 2.17, KOS-K6.04

## KOS-K6.07 Independent recovery verification and staged resumption

The operator shall reconcile interrupted work, fence superseded agents from executing, independently test the affected service function, and restore live operations in stages, returning immediately to fallback if any recovery verification fails.

**Verification criteria.** Recovery records verify reconciliation of interrupted transactions, revocation or fencing of superseded worker instances, passing independent functional tests before staged traffic restoration, and immediate reversion to fallback on failed verification.

**Critical failure.** The operator resumes full live operation solely because an internal alarm cleared, a process restarted cleanly, or the service self-reported healthy status.

*References:* 2.18, KOS-OP.04, KOS-K6.03

## KOS-K6.08 Verified operational handover and coverage continuity

The operator shall transfer active authority, operating mode, recent changes, open incidents, pending effects, and upcoming required decisions to an authorized successor, confirming successor observability and intervention capability, recording explicit acceptance, and invoking fallback if continuous coverage would lapse.

- (a) The outgoing operator shall provide a complete current-state briefing covering active authority, mode, recent changes, active restrictions, open incidents, pending external effects, and next required decisions.
- (b) The outgoing operator shall verify that the successor holds active observability and working stop-control access prior to transfer.
- (c) The handover shall record explicit timed acceptance by the successor; where qualified coverage cannot be confirmed, the outgoing operator shall invoke the approved fallback before standing down.

**Verification criteria.** Timestamped handover logs document full state transfer, successor verification of active restrictions and stop-control functionality, and recorded successor acceptance prior to outgoing operator release.

**Critical failure.** The operator leaves a standing service operating without qualified coverage or permits ambiguous or conflicting operational control during shift transfer.

*References:* KOS-OP.05, KOS-K6.04
