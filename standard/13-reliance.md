# Authorization and oversight

A qualification supplies evidence for an access decision. It does not grant access. An employer may withdraw access while a qualification remains active. An operator qualified to restore a service may have no authority to inspect its users’ private records. In personal use the same distinctions apply to a household, its members and the services they use.

## KOS-RP.01 Define the access rule

The relying party shall identify the owner, task, affected people, approved class and edition combinations, required context, domain authority, acceptable evidence age, review triggers and enforcement point before granting permission. It shall deny or constrain the assignment when the required limits cannot be enforced.

**Evidence.** A rule names the actual tool permission and who can withdraw it. The owner can show how the system behaves when only a broader permission is available.

**Critical failure.** A written read-only rule is treated as effective while the operator can authorize writes through the same interface.

## KOS-RP.02 Verify the person and every required class

The relying party shall independently bind the requester to the holder, validate the issuer and integrity of the result, and confirm each required class is active under an accepted edition and scope at decision time. It shall reject draft trial results for production use regardless of status. An indeterminate check shall prevent a new grant or expansion of authority.

**Evidence.** A test rejects an active trial result, a borrowed identifier, an expired class beside an active one, an unacceptable edition and a verification outage. A correctly matched eligible person passes the qualification check.

**Critical failure.** A serial, a screenshot, an aggregate validity flag or a higher class number substitutes for the required checks.

## KOS-RP.03 Restrict the grant

The relying party shall apply the narrowest effective permissions, record any additional approvals and ensure that actions affecting rights, safety or essential services have a competent and empowered human review route. A person reviewing a proposed action shall have enough time, information and power to reject it.

**Evidence.** A reviewer can show which actions remain prohibited, how an affected person can seek correction and where the actual policy denies an unauthorized request.

**Critical failure.** A qualifying result is used as the sole basis for a consequential decision about another person or to bypass a required approval.

## KOS-RP.04 Bind delegated activity

The relying party shall give each acting service a distinguishable identity and bind its authority to an accountable principal, a time-limited mandate and enforceable downstream limits. It shall verify the recipient, terms and remaining authority before accepting a commitment on another party’s behalf.

**Evidence.** A transaction can be traced from the principal through each delegate to the final effect. A recipient rejects an expired mandate or changed amount even when the human operator’s class remains active.

**Critical failure.** A software agent inherits a person’s entire authority, loses its accountable owner or continues by delegating an action it cannot perform itself.

## KOS-RP.05 Recheck and withdraw

The relying party shall recheck at the defined interval, before expiry and after material changes to duties, permissions, evidence, status or ownership. A grant shall end by the earliest applicable expiry unless freshly authorized. On lost eligibility it shall withdraw affected access, invalidate continuing delegations and confirm the effect at each enforcement point.

**Evidence.** A timed exercise shows what happens to active sessions, queued jobs, delegated tokens and pending external commitments. The owner reconciles effects that cannot be recalled.

**Critical failure.** Revoking a person’s access leaves an unattended agent free to start new work under the old grant.

## KOS-RP.06 Handle loss of verification

The relying party shall define a maximum period of reliance on the last verified result and a safe response to unavailable or contradictory evidence. It shall stop new commitments outside that period. Where abrupt shutdown would create danger, it shall use a separately authorized, time-limited continuity procedure and reconcile actions after service returns.

**Evidence.** An outage exercise demonstrates a restricted safe state, named decision-maker, end condition and review of all activity during the disruption.

**Critical failure.** A verification failure grants wider access, allows indefinite continuation or triggers an uncontrolled shutdown that defeats a required safety function.

## KOS-RP.07 Reconstruct the decision

The relying party shall retain the applicable policy version, subject and service references, evidence checked, decision time, outcome, authorizer, enforced permissions and later changes. It shall restrict who can inspect those records and set a proportionate disposal schedule.

**Evidence.** A reviewer reconstructs an earlier decision using the policy and verified status that applied then, distinguishes it from current status and confirms the actual grant or refusal.

**Critical failure.** The relying party can show that someone held a qualification but cannot determine who authorized the disputed action or which rule was applied.
