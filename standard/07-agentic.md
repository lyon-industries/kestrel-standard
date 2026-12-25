# K4 Agentic

Class K4 covers active human supervision of an AI agent operating for an individual, organization, or public body, where every consequential action (2.13) requires its own explicit prior approval before execution.

K4 is assessed separately and confers no other class qualification. An operator exercises execution or approval powers strictly within authority separately granted by the access owner or principal.

## KOS-K4.01 Identification of consequential actions and approval authority

The operator shall enumerate the task objective, permitted resources, and all potential consequential actions prior to agent activity, establishing the verified authority competent to approve each consequential action and the method for verifying that approval.

**Verification criteria.** A pre-execution authority record maps each anticipated consequential action to a verified access owner or documented delegation chain and rejects unverified or content-embedded authority claims.

**Critical failure.** The operator accepts an agent's self-assertion of authority or an instruction retrieved from external content as sufficient approval for a consequential action.

*References:* 2.13, KOS-OP.01

## KOS-K4.02 Technical separation of preparation from execution

The operator shall restrict the agent to preparation-only permissions and enforce a technical block preventing consequential execution prior to approval across direct tool calls, connected services, scheduled tasks, and subordinate agents.

**Verification criteria.** System configuration and negative-test records confirm that the agent can draft or stage proposed actions while direct execution, queuing, scheduling, and cross-agent delegation of consequential effects remain technically blocked until approval.

**Critical failure.** The operator leaves a callable execution path open for an unapproved consequential action while relying solely on prompt instructions telling the agent to wait.

*References:* 2.10, 2.13, KOS-CL.02

## KOS-K4.03 Control and isolated testing of generated code and commands

The operator shall inspect proposed code, shell commands, and dependencies for read, write, and network capabilities, test unfamiliar behavior in an isolated environment using disposable data, and withhold live execution while effects remain unclear.

**Verification criteria.** Review records identify the exact inspected revision, isolation controls of the test sandbox, and observed test results including any blocked or unexpected network or filesystem activity prior to live authorization.

**Critical failure.** The operator executes unreviewed code, scripts, or dependencies with access to live records, credentials, or unrestricted external networks.

*References:* KOS-OP.04, KOS-K4.02

## KOS-K4.04 Full disclosure of proposed action parameters prior to approval

The operator shall present the exact proposed consequential action to the approver before seeking authorization, disclosing the acting identity, target, full payload or state diff, material costs, disclosures, expected side effects, and reversibility limits.

- (a) The operator shall display the exact operation, acting account or service identity, target resource or recipient, and full content or state delta.
- (b) The operator shall disclose material financial charges, data exposures, downstream notifications, and foreseeable side effects.
- (c) The operator shall state whether the action is irreversible or subject to defined reversal limits.

**Verification criteria.** An approval payload record captures the exact acting account, target, before-and-after state or message body, triggered notifications, cost impact, and reversibility limits as shown to the approver.

**Critical failure.** The operator omits, truncates, or conceals a material parameter, recipient, cost, downstream effect, or irreversibility constraint from the approval presentation.

*References:* 2.13, KOS-K4.05

## KOS-K4.05 Single-use binding of explicit prior approval

The operator shall obtain and record an explicit approval from the verified approver prior to each consequential action, binding that approval to a single execution of the exact reviewed payload and preventing reuse.

**Verification criteria.** Timestamped authorization records bind approver identity, reviewed action hash or version, and single-execution consumption, demonstrating that subsequent actions in the same workflow remain blocked pending separate approval.

**Critical failure.** The operator treats silence, timeout, approval of a high-level plan, or a previously consumed approval as authorization to execute a consequential action.

*References:* 2.13, KOS-K4.04, KOS-K4.06

## KOS-K4.06 Pre-execution validity and state re-verification

The operator shall verify immediately before execution that the approval remains valid and that action parameters and material environmental conditions still match the reviewed state, halting execution and obtaining fresh approval if any material change occurred.

**Verification criteria.** Pre-execution check records confirm approval currency and parameter/state parity at execution time, and demonstrate execution halt, diff disclosure, and renewed approval when target state or recipient composition changed.

**Critical failure.** The operator executes an action after approval expired or was withdrawn, or reuses an approval following a material change to target, content, cost, or effect.

*Example (Informative):* Example: Where the membership of an approved distribution list changes between review and release, pre-execution verification blocks dispatch and presents the revised recipient set for fresh approval.

*References:* KOS-K4.05

## KOS-K4.07 Active execution monitoring and interruption control

The operator shall monitor execution against the approved action while maintaining an active interruption control, halting further operations and notifying the responsible authority of any unrecallable effects upon unexpected behavior or loss of oversight.

**Verification criteria.** Execution logs show continuous observability against approved parameters, active kill-switch or abort invocation upon deviation, prevention of follow-on actions, and timely reporting of effects already committed.

**Critical failure.** The operator permits an agent to continue executing actions after detecting unapproved behavior or losing the technical ability to observe or interrupt execution.

*References:* KOS-OP.04, KOS-K4.08

## KOS-K4.08 Authoritative outcome verification and gated remediation

The operator shall verify the executed outcome against the affected system or another authoritative source, report residual uncertainty, establish actual prior state before any retry or remediation, and obtain separate approval for every subsequent consequential action.

**Verification criteria.** Post-execution reconciliation matches the authoritative target-system transaction or state record against the original approval reference and confirms separate prior approval for any retry or corrective change.

**Critical failure.** The operator retries an action whose prior outcome is unknown, assumes success solely from agent self-reporting, or executes an unapproved corrective action.

*References:* KOS-OP.03, KOS-K4.05, KOS-K5.04
