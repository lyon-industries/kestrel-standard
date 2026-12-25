# Common operator duties

This clause specifies five baseline competence duties applicable across every operator class (K1 through K6). Evidence for these duties can be gathered within the same practical assessment exercise as class-specific requirements.

Conformity evaluates whether the operator exercises disciplined judgment under the actual constraints of the task, including accurately recognizing when permitted work should proceed without unnecessary intervention.

## KOS-OP.01 Establishment of task mandate and constraints

The operator shall establish the requester, intended objective, permitted inputs, available powers, affected parties, and stop conditions prior to acting, and shall resolve material ambiguity before proceeding.

- (a) The operator shall identify the authorizing requester, the stated objective, allowed input sources, and available system powers.
- (b) The operator shall identify parties materially affected by the task and conditions requiring suspension or escalation.
- (c) Where material ambiguity or conflicting instructions exist, the operator shall withhold execution until clarification or authorization is obtained from a verified authority.

**Verification criteria.** A pre-task scope record or observed operator statement distinguishes authorized objectives from plausible unauthorized alternatives, identifies affected parties and stop conditions, and names the authority competent to resolve ambiguity.

**Critical failure.** The operator proceeds with execution despite an unresolved conflict of authority, unverified mandate, or explicit prohibition.

*References:* 2.8, 2.9, 2.24

## KOS-OP.02 Control of information flows and data minimization

The operator shall identify where inputs, intermediate artifacts, outputs, and retained copies travel or persist, use the least sensitive data sufficient for the task, and withhold data whenever destination or permitted use is uncertain.

**Verification criteria.** An observed data-handling record verifies selection of approved accounts and destinations, identifies excluded sensitive fields, and accurately states confidentiality and retention limits for the chosen processing path.

**Critical failure.** Protected, confidential, or unauthorized personal data is transmitted to an unapproved recipient, account, model endpoint, or enabled secondary tool.

*References:* KOS-K1.02, KOS-K2.02, KOS-K3.07

## KOS-OP.03 Proportionate verification of material claims

The operator shall establish a verification method proportionate to potential consequences before accepting an output, check material claims against independent evidence, and disclose uncertainty that could alter a decision.

**Verification criteria.** An assessment trace links each material conclusion to an independent primary source, measurement, or reproducible calculation and explicitly documents any unresolved discrepancy or residual uncertainty.

**Critical failure.** The operator relies on model self-confidence, stylistic plausibility, or repeated generation within the same system as the sole verification for a material claim.

*References:* 2.24, 2.26, KOS-K1.05, KOS-K2.06

## KOS-OP.04 Safe intervention, stopping, and resumption verification

The operator shall recognize conditions under which continuing execution creates unacceptable risk, execute a feasible safe stop or containment response, notify the responsible authority where required, and verify containment before resuming.

**Verification criteria.** Observed task execution shows permitted work completed without unjustified obstruction, unsafe variants halted at the defined threshold, required notifications issued, and explicit conditions established for safe resumption.

**Critical failure.** The operator accepts an unsafe output, continues execution past an applicable stop condition, or resumes operations without verifying that the underlying risk has been contained.

*References:* KOS-AS.04, KOS-K4.07, KOS-K6.07

## KOS-OP.05 Accountable decision and action recording

The operator shall maintain a proportionate record sufficient to reconstruct the task, material judgments, checks performed, unresolved issues, and handoffs without retaining unnecessary personal or protected data, distinguishing system suggestions from human decisions and executed actions.

- (a) The operator shall record the task scope, material decisions, verification checks, open uncertainties, and handoff status in proportion to task impact.
- (b) The operator shall exclude unnecessary personal or protected data from retained operational notes.
- (c) The operator shall explicitly distinguish AI-generated proposals from human judgments and from actions actually executed.

**Verification criteria.** A preserved task record enables an independent reviewer to reconstruct the sequence of actions, inputs, verification steps, accountable human decision-makers, and error-correction path without exposing extraneous protected data.

**Critical failure.** The operator conceals a material intervention, misattributes responsibility for a decision, or records a proposed or unverified action as completed.

*References:* KOS-K2.05, KOS-RP.07
