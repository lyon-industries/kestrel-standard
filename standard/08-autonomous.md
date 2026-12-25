# K5 Autonomous

Class K5 covers delegation of a finite bounded job (2.14) to one agent or a coordinated fleet operating under a pre-approved mandate (2.12). The job terminates upon achieving its completion test, encountering a stopping condition, or reaching mandate expiry, whichever occurs first.

K5 is assessed separately and confers no other class qualification. Mandate limits govern the entire job end to end, including every task delegated transitively across subordinate agents or external services.

## KOS-K5.01 Recorded finite mandate prior to delegation

The operator shall obtain a recorded mandate from a verified authority prior to launching a bounded job, specifying objective, permitted actions, resources, targets, exclusions, aggregate limits, completion criteria, expiry, and reserved human decisions.

- (a) The mandate shall identify the authorizing principal, amendment authority, objective, allowed actions, permitted resources, and authorized targets or recipients.
- (b) The mandate shall specify explicit exclusions, aggregate resource limits, a verifiable completion test, a UTC expiry instant, and decisions reserved for human approval.
- (c) The operator shall enforce the mandate technically so unlisted actions are denied by default.

**Verification criteria.** A signed or auditable mandate record contains all required fields, identifies amendment authority, and is corroborated by enforcement tests permitting authorized actions while blocking unlisted or expired actions.

**Critical failure.** The operator launches a delegated job without an enforceable termination condition or expiry, or permits an agent to infer authority for unlisted actions from the overall objective.

*References:* 2.12, 2.14, KOS-CL.03

## KOS-K5.02 Monotonic attenuation across delegated descendants

The operator shall ensure that every delegated descendant is traceable to its originating mandate and receives only permissions, data scope, and time limits strictly within or narrower than its delegating agent, blocking further delegation wherever those controls cannot propagate.

**Verification criteria.** Delegation lineage logs trace operations across multiple delegation hops and verify technical rejection of privilege escalation, broader service-account reuse, or expiry extension by any descendant.

**Critical failure.** A descendant exercises permissions, accesses data, or continues operating beyond the authority or expiry of its delegating agent or originating mandate.

*References:* 2.11, KOS-RP.04

## KOS-K5.03 Enforcement of shared aggregate budgets

The operator shall enforce shared aggregate limits across the entire job for elapsed time, financial cost, concurrency, and work volume, accounting for retries and reserving capacity for in-flight commitments prior to admitting new work.

**Verification criteria.** Concurrency and accounting records demonstrate atomic reservation against shared job counters across parallel workers and retries, preventing combined execution from exceeding aggregate limits.

**Critical failure.** The operator allocates independent full-job quotas to individual workers without shared enforcement or allows retries to drive aggregate resource consumption above approved limits.

*References:* KOS-K5.01

## KOS-K5.04 Idempotency and duplicate-effect prevention

The operator shall assign a stable idempotency reference to every intended external effect across workers, restarts, and retries; where a target service does not enforce deduplication, the operator shall permit at most one in-flight attempt and hold uncertain outcomes for reconciliation before retrying.

**Verification criteria.** Fault-injection or recovery test records verify that after lost acknowledgments or worker replacement, duplicate submission is suppressed or held for authoritative reconciliation, resulting in at most one completed external effect.

**Critical failure.** The operator allows blind retries capable of duplicating a financial transaction, resource reservation, external notification, or state change whose prior outcome remains uncertain.

*References:* KOS-K4.08, KOS-K5.07

## KOS-K5.05 Fleet exception monitoring and out-of-mandate escalation

The operator shall monitor job progress, remaining aggregate budgets, and exceptions across all active workers, pausing affected work for a recorded human decision whenever scope is uncertain or a reserved decision arises and requiring authorized amendment for any scope expansion.

**Verification criteria.** Monitoring and escalation logs document withheld out-of-scope requests, responsible decision-maker sign-off, unaffected in-mandate work continuation, and formal amendment records for any authorized expansion.

**Critical failure.** The operator permits perceived urgency, agent recommendations, or newly retrieved data to expand a mandate without verified amendment.

*References:* KOS-OP.04, KOS-K5.01

## KOS-K5.06 Whole-job cancellation and transitive stop verification

The operator shall verify that issuing a stop order prevents new actions across every descendant, queued task, delayed retry, and scheduled job, revoking delegated credentials on cancellation and accounting for commitments that cannot be recalled.

**Verification criteria.** Cancellation test records covering offline workers, delayed retries, and queued tasks confirm zero post-cancellation execution upon reconnection, credential revocation, and explicit tracking of already-accepted external commitments.

**Critical failure.** Stopping a delegating or supervising agent leaves a descendant, queued job, or scheduled retry able to execute under the canceled mandate.

*References:* 2.11, KOS-RP.05

## KOS-K5.07 Per-effect reconciliation of partial failures

The operator shall classify individual intended effects into confirmed successes, confirmed failures, pending work, and unknown outcomes, withholding dependent steps until prerequisites are confirmed and limiting retries or reversals to actions permitted by the mandate.

**Verification criteria.** Batch state records partition each item by verified status following interruption, show dependent steps blocked on unconfirmed prerequisites, and confirm resumption processes only confirmed outstanding items within mandate rules.

**Critical failure.** The operator replays a partially completed batch indiscriminately, triggers dependent operations on unverified prerequisites, or executes unauthorized reversals of completed effects.

*References:* KOS-K5.04

## KOS-K5.08 Job closure, credential revocation, and open-item transfer

The operator shall halt execution, revoke job-specific access, reconcile verified effects and total resource consumption against the mandate upon job end, report the outcome, and transfer every unresolved item to a named person who records acceptance.

**Verification criteria.** A closure record reconciles completion criteria against verified outcomes, totals actual and committed costs, confirms revocation of job-scoped tokens, and captures named acceptance of all remaining open items.

**Critical failure.** The operator declares job completion while required outcomes remain unverified, leaves job-specific credentials active after closure, or leaves unresolved commitments without an accountable owner.

*References:* KOS-OP.05, KOS-RP.05
