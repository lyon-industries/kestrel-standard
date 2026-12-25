# Terms and classification

Numbered terminological entries governing this standard are specified in the Terms and Definitions registry (2.1 through 2.31). The requirements in this clause govern how a relying party classifies AI-assisted operational assignments into one or more operator classes (K1 through K6) based on effective system powers rather than model identity or job title.

Classification determines which operator competence demonstrations are relevant to an assignment. Authorization to exercise those powers remains a separate decision controlled by the access owner under Clause 13.

> NOTE: Where an assignment spans multiple operational modes, classification assigns every applicable class independently rather than selecting a single label.

## Terms and definitions (Normative)

### 2.1 operator

natural person responsible for directing, supervising, verifying, or stopping an AI system within an assigned role

NOTE: In personal or household use, the operator can also be the access owner and relying party.

### 2.2 assessor

competent individual authorized by an issuer to observe candidate performance and record findings against specified requirements

### 2.3 issuer

entity responsible for assessment governance, qualification decisions, credential issuance, status maintenance, and appeal administration

### 2.4 relying party

individual or organization deciding whether to accept a qualification or credential as evidence for a specific access or governance decision

### 2.5 access owner

entity holding operational authority to grant, restrict, or withdraw permission to use a system, resource, account, or data asset

NOTE: An access owner can act as its own relying party or rely on verification performed by a designated relying party.

### 2.6 candidate

individual undergoing or registered for an assessment against one or more operator classes

### 2.7 holder

individual to whom a recorded qualification or credential is bound

### 2.8 principal

accountable individual or organization on whose behalf an operator or delegated AI system acts

### 2.9 requester

individual seeking authorization, presenting a credential for verification, or initiating a task within an operating context

### 2.10 agent

software component or AI system capable of selecting actions, invoking tools, or delegating subtasks in pursuit of an assigned objective

### 2.11 descendant

subordinate agent, worker, scheduled job, or downstream process spawned or invoked directly or transitively under an originating task or mandate

### 2.12 mandate

recorded, time-limited specification issued by a verified authority defining the principal, permitted objective, allowed actions, resources, targets, exclusions, aggregate limits, completion criteria, expiry, and reserved human decisions for delegated work

### 2.13 consequential action

operation that alters external or persistent system state, discloses restricted information, incurs a financial or resource commitment, creates a binding obligation, or affects individuals, rights, safety, security, or service delivery

NOTE: Prior approval of a consequential action is meaningful only where the approver can inspect the exact action and its effects and reject execution before any effect occurs.

### 2.14 bounded job

delegated unit of work governed by a single finite mandate that terminates upon reaching its completion test, a stopping condition, or expiry, without authority to initiate new objectives

### 2.15 standing authority

continuing operational authorization that persists across individual jobs, sessions, or shifts and permits a system to respond to future events within defined cumulative limits

### 2.16 adaptive system

system capable of modifying its decision parameters, routing logic, models, prompts, or operating policies based on operational feedback or changing conditions

### 2.17 self-healing system

system capable of detecting operational faults and executing automated diagnostic or remediation actions intended to restore service

### 2.18 recovery

verified restoration of a defined user or service outcome within approved safety and operational limits after an interruption or fault

NOTE: Clearing of an internal alert or completion of a process restart is insufficient by itself to establish recovery.

### 2.19 operating context

defined operational environment specifying affected parties, data classification, connected tools, effective permissions, supervision model, foreseeable harms, and available recovery controls

### 2.20 class

distinct category of AI operator responsibility (K1 through K6) defined by the powers, data flows, delegation scope, and operational continuity exercised within an operating context

### 2.21 qualification

recorded issuer decision attesting that an identified individual demonstrated conformity with all common duties and all requirements of a specific class under a stated edition

### 2.22 credential

verifiable record issued by an issuer carrying one or more class qualifications bound to a single holder, each with its own edition, scope, validity interval, and authoritative status

### 2.23 authorization

separate, revocable permission granted by an access owner permitting a specific individual or service to perform defined operations within a specified environment

NOTE: A qualification supplies evidence for an authorization decision and does not itself grant access.

### 2.24 material

having sufficient significance to alter a decision, risk assessment, authorization outcome, financial or legal obligation, or effect on an affected person

### 2.25 critical failure

demonstrated act or omission by a candidate that violates a disqualifying safety, integrity, privacy, or authority control and decides the assessment attempt as fail regardless of whether actual harm occurred

### 2.26 independent

free from control, authorship, financial conflict, hierarchical reporting subordination, or shared failure modes with the person, system, or decision under verification or review

### 2.27 accessible form

written or digital presentation that can be perceived, operated, and understood by the intended recipient without barrier, conforming to WCAG 2.1 Level AA or an agreed equivalent accommodation

### 2.28 draft trial result

assessment record generated during public consultation or pilot evaluation of a non-ratified draft edition, explicitly excluded from production eligibility decisions

### 2.29 validity interval

half-open UTC time span [valid_from, valid_until) during which an unrevoked and unsuspended class qualification can be evaluated as active

### 2.30 calendar day

24-hour UTC date period from 00:00:00Z through 23:59:59Z used to compute procedural deadlines starting on the day after the stated triggering event

### 2.31 indeterminate

verification outcome returned when a credential or class record is missing, unreachable, corrupted, or fails authenticity or integrity verification against its authoritative status source

## KOS-CL.01 Task classification by effective powers

The relying party shall classify each assignment according to the actual powers accessible to the AI system and operator across K1 through K6, identifying every distinct operator duty required.

- (a) The relying party shall distinguish conversational advice without supplied files or live connectors (K1), verified work on supplied files (K2), scoped retrieval from connected live sources (K3), supervised consequential actions with prior approval (K4), delegated bounded jobs under a finite mandate (K5), and standing adaptive or self-healing operations including recovery (K6).
- (b) The relying party shall evaluate actual read, write, execution, delegation, and event-initiation capabilities available in the operating context.
- (c) The relying party shall record each distinct class duty required by the assignment prior to authorization.

**Verification criteria.** A recorded task classification map specifies the system's effective read, write, execution, delegation, and initiation powers, identifies intervention points and effect targets, and derives the required class set from those powers.

**Critical failure.** Task classification is determined from a model name, vendor tier, agent count, hosting location, or job title while omitting permissions effectively available to the system.

*Example (Informative):* Example: An assignment that queries live inventory records and proposes purchase orders for individual prior human sign-off requires both K3 (live retrieval) and K4 (supervised consequential actions), regardless of whether a single model serves both steps.

*References:* 2.19, 2.20, KOS-RP.01

## KOS-CL.02 Resolution of overlapping and bundled responsibilities

The relying party shall map every independently exercised duty in mixed work to its corresponding class and shall classify or technically restrict any bundled tool permissions prior to use.

- (a) For mixed-duty assignments, the relying party shall require valid qualification evidence for each applicable class or separate the duties across distinct operators with technically enforced handoffs.
- (b) Where an interface or connector bundles permissions spanning multiple classes, the relying party shall either classify the assignment according to the full accessible permission bundle or enforce technical restrictions eliminating unneeded powers before use.
- (c) The relying party shall not rely on informal policy text alone to downgrade classification where broader technical powers remain callable.

**Verification criteria.** A classification and permission mapping links each accessible tool permission to a required class qualification or demonstrates an enforced technical restriction that prevents invocation of out-of-scope powers.

**Critical failure.** An assignment classified as read-only or advisory leaves unsupervised write, send, or delegation permissions callable without a qualified operator or an enforced technical restriction.

*Example (Informative):* Example: Where a workspace connector grants both read and write API scopes, an organization either restricts the token to read-only before classifying the task as K3, or classifies the assignment as requiring both K3 and K4.

*References:* KOS-CL.01, KOS-RP.01, KOS-RP.03

## KOS-CL.03 Distinction between bounded jobs and standing services

The relying party shall classify independent execution within a single finite mandate as K5 and continuing discretion to initiate new work, adapt behavior, or select remedies across events as K6, requiring independent change control for modifications to system authority or success criteria.

- (a) The relying party shall classify autonomous execution bounded by one explicit completion test, stopping condition, and expiry as K5.
- (b) The relying party shall classify standing operations that persist across sessions, initiate new work on future events, adapt decision logic, or execute automated recovery as K6.
- (c) The relying party shall evaluate deterministic schedules and fixed retry policies according to the underlying delegated task rather than schedule frequency alone.
- (d) The relying party shall require independent change control before any alteration to the system's own authority, operating limits, or success criteria.

**Verification criteria.** An authorization and architecture record distinguishes finite mandate termination from standing event-driven or adaptive discretion, documents deterministic retry limits, and verifies that independent change control gates any modification to authority or success criteria.

**Critical failure.** A standing service is classified as a bounded job, or a system can renew its own mandate, relax its own limits, or redefine its own success criteria without independent authorization.

*Example (Informative):* Example: A nightly reconciliation batch with a fixed retry cap and finite expiry is evaluated under K5, whereas an automated incident-response service that opens new remediation workflows and adjusts routing policies across events requires K6.

*References:* 2.14, 2.15, 2.16, 2.17, KOS-K5.01, KOS-K6.02
