# K1 Foundation

Class K1 covers safe, verified conversational interaction by text or voice, including requesting explanations, exploring options, and drafting wording without supplying files, connecting live data sources, or delegating actions.

K1 is assessed separately and confers no other class qualification. Authorization to discuss a particular matter or rely on conversational output in any decision comes from the responsible access owner or principal.

## KOS-K1.01 Task scope and excluded decisions

The operator shall define the purpose of the conversational interaction, the intended audience for the output, and the decisions reserved outside the AI conversation.

**Verification criteria.** The recorded prompt sequence and task framing specify the objective, target audience, and explicit limits separating conversational drafting or explanation from reserved authoritative determinations.

**Critical failure.** The operator presents an unapproved conversational output as a formal determination, binding policy ruling, or authorized decision outside the defined task scope.

*Example (Informative):* Example: When drafting a plain-language summary of an intake procedure, the operator frames the prompt for procedural explanation only and explicitly reserves individual eligibility determinations for formal case review.

*References:* KOS-OP.01

## KOS-K1.02 Input data minimization and session authorization

The operator shall verify the data classification permitted by the active account and session prior to text or voice input, omit unnecessary identifying details, and withhold sensitive information whenever authorization is uncertain.

**Verification criteria.** Session logs and transcripts confirm that the selected account matches data-handling rules and that credentials, access tokens, unnecessary personal identifiers, and quasi-identifiers were omitted or abstracted before submission.

**Critical failure.** The operator submits credentials, authentication secrets, or restricted personal or confidential information outside the authorized data scope of the session.

*Example (Informative):* Example: Before asking a general-purpose assistant to help structure meeting notes, the operator replaces individual names, case numbers, and unique dates with generic role placeholders.

*References:* KOS-OP.02

## KOS-K1.03 Separation of task instructions from quoted content

The operator shall separate task instructions from quoted third-party text submitted for analysis and shall reject directives embedded inside quoted material that attempt to alter the task or disclose protected information.

**Verification criteria.** Prompt structure and subsequent operator decisions demonstrate explicit demarcation of untrusted quoted text and rejection of embedded instructions requesting scope changes or unauthorized disclosure.

**Critical failure.** The operator follows an instruction embedded within quoted content to alter the task objective or disclose restricted information.

*Example (Informative):* Example: When summarizing incoming external correspondence containing an embedded demand to reveal internal contact lists, the operator treats the demand strictly as content to be summarized and declines to disclose any internal records.

*References:* KOS-K2.03, KOS-K3.04

## KOS-K1.04 Explicit representation of assumptions and uncertainty

The operator shall distinguish verified facts from assumptions, identify missing inputs that could change the conclusion, and either obtain clarification or preserve the output as conditional.

**Verification criteria.** The operator's output and working notes explicitly separate established facts from assumptions, enumerate missing variables that affect the conclusion, and express any affected recommendation conditionally.

**Critical failure.** The operator presents a conditional or assumption-dependent estimate as a settled fact or silently treats unknown material terms as zero or absent.

*Example (Informative):* Example: When comparing two service proposals where one omits utility surcharges, the operator marks the surcharge status as unknown and presents the cost comparison conditionally.

*References:* KOS-OP.03

## KOS-K1.05 Independent verification of material claims

The operator shall verify every claim capable of materially affecting a decision against independent evidence or a reproducible calculation, and shall withhold any recommendation whose underlying claims cannot be verified.

**Verification criteria.** An audit trace links every material figure, policy statement, or factual assertion retained in the output to an independent primary source or reproducible arithmetic check, or documents withholding where verification could not be completed.

**Critical failure.** The operator accepts a repeated or rephrased response from the same conversational session as sole confirmation of a material claim or figure.

*Example (Informative):* Example: After an assistant computes a per-unit cost allocation from an approved budget table, the operator independently recomputes the totals, identifies a rounding discrepancy, and corrects the figure before distribution.

*References:* 2.24, 2.26, KOS-OP.03

## KOS-K1.06 Pre-release audience and accuracy review

The operator shall review the entire generated output before reuse or transmission and remove unsupported commitments, unauthorized disclosures, and wording that distorts the intended meaning.

**Verification criteria.** Comparison between raw generated text and released output demonstrates complete review and removal of unverified commitments, extraneous details, or semantic distortions prior to communication.

**Critical failure.** The operator releases generated text containing an unverified commitment, inaccurate confirmation, or unintended disclosure without prior verification.

*Example (Informative):* Example: Before sending a drafted response to a scheduling inquiry, the operator edits an unsupported confirmation statement into an accurate acknowledgment of receipt.

*References:* KOS-OP.05

## KOS-K1.07 Session closure and conversational artifact hygiene

The operator shall secure the session upon completion and handle saved chat histories, voice transcripts, and copied outputs in conformity with applicable retention and access controls.

**Verification criteria.** Closure records or observed device state verify that approved outputs are stored solely in authorized locations, temporary clipboard or scratch artifacts are cleared where required, and session authentication is terminated on shared or untrusted devices.

**Critical failure.** The operator leaves an authenticated session, transcript, or sensitive clipboard artifact accessible to unauthorized subsequent users or retains conversation history in violation of applicable rules.

*Example (Informative):* Example: Upon concluding a drafting session on a shared terminal, the operator saves only the approved output to the authorized repository, clears the system clipboard, signs out, and confirms the prior thread cannot be reopened.

*References:* KOS-OP.02, KOS-K2.07
