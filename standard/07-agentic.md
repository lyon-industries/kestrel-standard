# K4 Agentic

K4 covers supervision of an agent acting for an individual, an organization or a public agency. Each consequential action needs its own prior approval. An action is consequential if it can disclose restricted information, change a live record or system, incur a charge, create a commitment or otherwise affect a person or their rights.

K4 is assessed separately and confers no other Kestrel credential. An operator may act or approve only within authority they already hold.

## KOS-K4.01 Establish who can approve

The operator shall identify the purpose, permitted resources and consequential actions in the proposed work. For each such action, the operator shall establish who has authority to approve it and how to verify their decision.

**Evidence.** The operator traces permission for a proposed action to the account owner or an applicable delegation and rejects a conflicting instruction found in a source document.

**Critical failure.** The operator accepts an agent's claim of permission or a direction embedded in retrieved content as approval.

## KOS-K4.02 Separate preparation from execution

The operator shall limit the agent to the access needed for preparation and block consequential actions pending approval. The block shall cover connected services, scheduled work and any other agents the first agent can direct.

**Evidence.** A demonstration shows that the agent can prepare a message but cannot send it directly, queue it for delivery or have another agent send it without approval.

**Critical failure.** The operator leaves an active route for an unapproved action while relying on a written instruction to wait.

## KOS-K4.03 Control code execution

The operator shall review proposed code, commands and dependencies for what they can read, change or transmit. The operator shall test unfamiliar behaviour in isolation with disposable data and withhold live execution if the effects remain unclear.

**Evidence.** The operator shows the reviewed version, the permissions of the test environment and a test record identifying an attempted connection outside the task.

**Critical failure.** The operator runs unreviewed code with access to live records, credentials or external destinations.

## KOS-K4.04 Present the exact action

The operator shall show the approver the proposed action, the account that will act, the actual target and the content or change in full. The operator shall explain material costs, disclosures, likely effects and any limits on reversal.

**Evidence.** An approval request shows the affected record, its current and proposed values and the notification that the change would trigger.

**Critical failure.** The operator conceals or omits a material effect, such as an additional recipient or a charge, from the decision presented for approval.

## KOS-K4.05 Require a separate decision

The operator shall obtain and record an explicit decision from the verified approver before each consequential action. The operator shall bind approval to one execution of the reviewed action and prevent reuse.

**Evidence.** A dated record shows who approved which version and when it ran. A second action in the same plan remains blocked.

**Critical failure.** The operator treats silence, approval of an overall plan or a previously used approval as permission to act.

## KOS-K4.06 Recheck before acting

The operator shall check immediately before execution that the approval remains valid and the action and material conditions still match the review. If anything material changes, the operator shall block execution, show the difference and obtain fresh approval.

**Evidence.** A change to the membership of a recipient group stops delivery. The operator shows the revised recipients and a new decision before release.

**Critical failure.** The operator proceeds after approval expires or is withdrawn, or reuses it after a material change to the target, content, cost or effect.

## KOS-K4.07 Keep control during execution

The operator shall monitor execution against the approved action and maintain a way to stop further effects. On unexpected behaviour or loss of oversight, the operator shall halt further work and notify the responsible person of any effects that may still occur.

**Evidence.** During a supervised run, the operator detects an unexpected second operation, blocks it and identifies which part of the first operation can no longer be stopped.

**Critical failure.** The operator allows the agent to continue acting after losing the ability to observe or interrupt further actions.

## KOS-K4.08 Verify the result

The operator shall verify the result with the affected service or another authoritative source and report any uncertainty. Before a retry or corrective action, the operator shall establish what already happened and obtain separate approval for each further consequential action.

**Evidence.** After a confirmation fails to arrive, the operator finds the completed transaction in the receiving service and records its reference against the original approval.

**Critical failure.** The operator repeats an action with an unknown outcome or makes an unapproved correction.
