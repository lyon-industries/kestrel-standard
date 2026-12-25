# Authorization and oversight

This clause specifies requirements for relying parties and access owners using operator qualifications as input to system authorization and runtime oversight decisions.

A qualification supplies evidence of demonstrated operator competence; it does not itself grant authorization (2.23). An access owner can withhold or withdraw access while an operator's qualification remains active, and qualification in one class confers no right to access unrelated sensitive records. These distinctions apply equally to organizational environments and personal or household setups.

## KOS-RP.01 Specification of access policy and technical enforcement points

The relying party shall define and record the access policy before granting authorization, identifying the access owner, task scope, affected parties, accepted class and edition combinations, required operating context, domain authority, maximum evidence age, review triggers, and technical enforcement points, denying or restricting the assignment where required limits cannot be enforced.

- (a) The access policy shall specify the access owner, permitted task, affected parties, required class set under Clause 02, accepted standard editions, operating context, and separate domain or statutory prerequisites.
- (b) The access policy shall specify maximum acceptable verification-cache age, recheck triggers, and the exact technical enforcement point controlling each tool permission.
- (c) Where available technical controls cannot enforce the specified scope limits, the relying party shall deny or narrow the assignment rather than relying solely on written instructions.

**Verification criteria.** A versioned access policy maps every required class and domain prerequisite to concrete technical enforcement points and revocation owners, verified against negative tests where only broader tool permissions exist.

**Critical failure.** A written read-only or class-restricted policy is treated as enforced while the technical interface allows the operator or agent to invoke unrestricted write or higher-class powers.

*References:* 2.5, 2.23, KOS-CL.01, KOS-CL.02

## KOS-RP.02 Holder binding and per-class active status verification

The relying party shall independently verify holder binding, issuer authenticity, record integrity, accepted edition, operating-context scope, and active status for every required class at decision time, rejecting all draft trial results for production use and blocking new grants or authority expansion on any indeterminate check.

- (a) The relying party shall independently bind the presenting requester to the credential holder.
- (b) The relying party shall cryptographically or authoritatively validate issuer identity, record integrity, accepted edition, and scope.
- (c) The relying party shall verify that each individual required class evaluates to active under KOS-CR.03 at decision time.
- (d) The relying party shall reject every draft trial result for production authorization regardless of its active status.
- (e) Upon receiving an indeterminate outcome, the relying party shall refuse any new authorization grant or expansion of existing authority.

**Verification criteria.** Verification integration tests confirm rejection of active draft trial results, unverified or borrowed identifiers, expired classes alongside active classes, unaccepted editions, and verification outages, while accepting matched active holders.

**Critical failure.** A bare serial number, static screenshot, aggregate credential flag, or qualification in a different class number is accepted in place of holder binding and per-class active verification.

*References:* 2.28, 2.31, KOS-CR.02, KOS-CR.03

## KOS-RP.03 Least-privilege grant and empowered human review

The relying party shall grant only the narrowest permissions technically required for the assignment, record all supplementary approvals, and ensure that actions affecting individual rights, safety, or essential services include a competent human review route equipped with sufficient time, information, and authority to reject the action.

**Verification criteria.** Enforcement configurations verify least-privilege denials on out-of-scope actions, document redress or challenge procedures for affected individuals, and demonstrate human reviewer authority and tooling to block execution.

**Critical failure.** A qualification record is used as sole justification for an adverse decision affecting another person or to bypass a required independent approval or human review safeguard.

*References:* 2.13, KOS-CL.02, KOS-K4.04

## KOS-RP.04 Identity and mandate binding for delegated services

The relying party shall assign each acting agent or service a distinct machine identity bound to an accountable principal, a time-limited mandate, and enforceable downstream scope limits, verifying recipient, terms, and remaining authority before accepting any delegated commitment.

**Verification criteria.** Service identity and authorization logs trace every delegated transaction from accountable principal through intermediate delegates to final effect, and demonstrate downstream rejection of expired mandates or altered parameters even while the human operator's qualification remains active.

**Critical failure.** An AI agent inherits a human principal's ambient credentials, executes without an identifiable accountable principal, or circumvents permission restrictions by delegating prohibited actions to another service.

*References:* 2.8, 2.10, 2.12, KOS-K5.02

## KOS-RP.05 Periodic re-verification and complete access withdrawal

The relying party shall re-verify eligibility at defined intervals, prior to credential expiry, and upon material changes to duties, permissions, credential status, or ownership, terminating grants at the earliest applicable expiry and revoking active sessions and continuing delegations upon loss of eligibility.

- (a) The relying party shall schedule re-verification at defined intervals, before the earliest class valid_until instant, and upon status change notifications or role changes.
- (b) Every authorization grant shall expire automatically no later than the earliest applicable validity limit unless freshly re-authorized.
- (c) Upon lost eligibility or access withdrawal, the relying party shall revoke affected access, invalidate continuing agent delegations and queued tokens, confirm enforcement at every target system, and reconcile unrecallable external commitments.

**Verification criteria.** Timed revocation exercises demonstrate termination of active sessions, queued jobs, delegated service tokens, and confirmation across every enforcement point, paired with reconciliation of committed external effects.

**Critical failure.** Withdrawing a user's access or receiving a credential revocation leaves an unattended agent, scheduled task, or delegated token able to initiate new work under the prior grant.

*References:* KOS-K5.06, KOS-K6.01, KOS-CR.05

## KOS-RP.06 Fail-closed handling of verification loss

The relying party shall establish a bounded maximum grace period for relying on a previously verified result and a safe fail-closed response to unavailable or contradictory verification evidence, halting new commitments once that period expires and using only a separately authorized, time-limited continuity procedure where abrupt shutdown would cause harm.

**Verification criteria.** Outage runbooks and drill records verify bounded cache expiry, fail-closed refusal of new grants or commitments during prolonged verification loss, named authorization and expiry of any safety-continuity override, and post-restoration reconciliation of all activity executed during the outage.

**Critical failure.** A verification outage defaults to fail-open access, permits indefinite reliance on stale cached status, expands privileges, or triggers an uncontrolled shutdown that defeats a safety-critical function.

*References:* 2.31, KOS-CR.06, KOS-K6.04

## KOS-RP.07 Point-in-time authorization audit trail

The relying party shall retain point-in-time authorization records capturing policy version, subject and service references, verification evidence checked, UTC decision timestamp, outcome, authorizer identity, enforced permissions, and subsequent changes, protecting audit access and applying a proportionate disposal schedule.

- (a) Authorization logs shall preserve the policy version, pseudonymous or authorized subject and service references, verified credential status snapshot, UTC timestamp, grant or refusal outcome, authorizing entity, and enforced permission scope.
- (b) Audit logs shall separate historical status observed at decision time from current credential status.
- (c) The relying party shall restrict inspection of authorization records to authorized reviewers and enforce a proportionate retention and disposal schedule consistent with data protection obligations.

**Verification criteria.** Audit reconstruction tests reproduce an historical authorization decision from the exact policy version and status snapshot active at decision time, confirm actual enforced permissions, and enforce access and retention limits.

**Critical failure.** The relying party can demonstrate only that an individual held a qualification at some point without reconstructing who authorized a disputed action, under which policy version, or with what enforced scope.

*References:* KOS-OP.05, KOS-RP.01
