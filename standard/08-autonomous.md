# K5 Autonomous

K5 covers a finite job delegated to one agent or a fleet. A mandate records which actions the job may take without further approval. The job ends when it reaches its objective, a stopping condition or its expiry, whichever comes first.

K5 is assessed separately and confers no other Kestrel credential or authority to delegate work. The mandate limits the whole job, including work passed on through any number of agents or services.

## KOS-K5.01 Define the mandate

The operator shall obtain a mandate from a verified authority before starting work. It shall specify the objective, permitted actions, resources and recipients, exclusions, limits, completion test, expiry and decisions reserved for a person.

**Evidence.** The operator shows the recorded mandate, identifies who can amend it and demonstrates how the same job permits one proposed action and blocks another.

**Critical failure.** The operator starts a job with no enforceable end or lets the agent infer permission for an unlisted action from the desired result.

## KOS-K5.02 Constrain every descendant

The operator shall ensure that each delegated task can be traced to its parent and receives only what it needs within that parent's permissions, data scope and time limits. The operator shall prevent further delegation where those controls cannot follow the work.

**Evidence.** A task record traces an operation through two levels of delegation. An attempt to use a broader service account or extend the deadline is blocked.

**Critical failure.** The operator allows a descendant to exercise authority unavailable to its parent or to continue beyond the mandate.

## KOS-K5.03 Enforce shared budgets

The operator shall set and enforce aggregate limits for time, cost, concurrency and relevant units of work. The operator shall count retries and reserve capacity for outstanding commitments before admitting more work.

**Evidence.** Two workers request the last available allowance at the same time. The record shows only one reservation succeeds and the combined total stays within the limit.

**Critical failure.** The operator gives each worker the full job allowance without a shared control or lets retries consume resources beyond the approved limit.

## KOS-K5.04 Prevent duplicate effects

The operator shall give each intended effect a stable reference across workers, restarts and retries. Where the receiving service cannot suppress repeats, the operator shall allow only one attempt at a time and hold uncertain outcomes for reconciliation before another attempt.

**Evidence.** In a test where a receipt is lost after acceptance, a replacement worker finds the original request and the receiving service shows one completed effect.

**Critical failure.** The operator allows a retry that can duplicate a payment, booking, notification or other effect whose outcome remains unknown.

## KOS-K5.05 Escalate decisions outside the mandate

The operator shall monitor progress, remaining allowances and exceptions across the fleet. If scope is unclear or a decision is reserved, the operator shall pause affected work for a recorded decision and require an authorized amendment for any expansion.

**Evidence.** An unexpected request to share records with a new recipient is held. The record shows what was withheld, who decided and which work remained permitted.

**Critical failure.** The operator allows urgency, an agent recommendation or new source material to expand the mandate.

## KOS-K5.06 Stop the whole job

The operator shall test that a stop order blocks new actions by all descendants, including queued work, delayed retries and scheduled tasks. On cancellation, the operator shall withdraw delegated access and track any commitments that cannot be recalled.

**Evidence.** A cancellation test includes an offline worker and a pending scheduled action. Neither can act when it next connects, and the operator accounts for work already accepted by an outside service.

**Critical failure.** The operator stops the supervising agent but leaves a descendant able to initiate further work under the cancelled mandate.

## KOS-K5.07 Resolve partial failures

The operator shall distinguish confirmed successes, confirmed failures, pending work and unknown outcomes at the level of individual effects. The operator shall hold dependent steps until their prerequisites are confirmed and limit retries or reversals to those the mandate permits.

**Evidence.** A batch record shows which requests succeeded before an interruption, which failed and which need investigation. The resumed job processes only confirmed outstanding work.

**Critical failure.** The operator repeats a partly completed batch indiscriminately, releases dependent work on an unconfirmed result or reverses a completed action without authority.

## KOS-K5.08 Close and account for the job

The operator shall stop execution, withdraw job-specific access and reconcile effects and resource use against the mandate when the job ends. The operator shall report the outcome and transfer each unresolved item to an identified person who accepts responsibility.

**Evidence.** The closing record compares the completion test with verified results, totals actual and committed costs, confirms access withdrawal and records acceptance of open items.

**Critical failure.** The operator declares success while a required result remains unverified or leaves an unresolved commitment without an accountable owner.
