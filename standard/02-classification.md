# Terms and classification

An operator is the person responsible for directing, supervising or stopping an AI system within an assigned role. An assessor evaluates observed work. The issuer controls qualification decisions and status. A relying party is the person or organization that decides whether to accept evidence for a particular use. An access owner controls the actual permission. In a personal setting the operator may also be the access owner.

An agent selects steps or tools in pursuit of a goal. A mandate defines the principal on whose behalf it acts, the permitted objective, resources, targets, duration and limits. A consequential action changes state or exposes information in a way that could affect people, rights, safety, money, security or service delivery. An approval is meaningful only if the reviewer can understand and reject the action before its effect.

A bounded job ends at an explicit completion or stopping condition and cannot take up new objectives on its own. Standing authority survives a job or session and permits a response to future events. Recovery means restoring a defined user or service outcome within safe limits. An alert clearing by itself is insufficient evidence of recovery.

An operating context describes the environment, people affected, data sensitivity, tools, permissions, supervision, possible harms and available recovery controls. A class describes the kind of responsibility exercised in that context. A qualification is the recorded assessment outcome. A credential is the verifiable record that carries one or more such outcomes. Authorization is a separate, revocable permission from the access owner.

## KOS-CL.01 Classify the actual task

The relying party shall distinguish conversational advice (K1), verified work on supplied material (K2), retrieval from connected sources (K3), supervised consequential actions (K4), delegated bounded jobs (K5) and standing adaptive operations including recovery (K6). It shall identify each distinct duty required by the assignment.

**Evidence.** A task map shows what the system may read, change, delegate and initiate, who intervenes and where each action takes effect.

**Critical failure.** Classification relies on the model name, number of agents or job title while ignoring the permissions actually available.

## KOS-CL.02 Resolve overlapping responsibilities

The relying party shall map independently exercised duties to their respective classes. For mixed work it shall require each relevant result or separate the duties between operators with enforced handoffs. Where a tool bundles permissions, it shall classify the accessible bundle or restrict it before use.

**Evidence.** A person who designs access to live data and approves outgoing orders needs evidence for K3 and K4. Someone who only approves a prepared order may need K4 alone.

**Critical failure.** A read-only assignment leaves unsupervised write access available without a qualified operator or an enforced restriction.

## KOS-CL.03 Distinguish a job from a service

The relying party shall treat independent action within one finite mandate as K5 and continuing discretion to initiate new work or select remedies across events as K6. It shall evaluate deterministic schedules and fixed retries by the underlying delegated task. It shall require independent change control for alterations to the system’s own authority or success criteria.

**Evidence.** A run ends when one batch completes. A service can accept the next batch, adapt its response and attempt recovery without a fresh instruction. The permission record distinguishes these cases.

**Critical failure.** A service can renew its own mandate, relax its limits or redefine success without independent authorization.
