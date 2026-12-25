# Identity and assessment integrity

This clause specifies identity verification, permitted-assistance disclosure, accessibility accommodation, irregularity handling, evidence custody, and retention safeguards applicable equally to remote and in-person assessments.

These controls are designed to verify candidate authorship and fairness without requiring candidates to expose unrelated private work or surrender retained copies of government identity documents.

## KOS-IN.01 Candidate identity and session continuity verification

The assessor shall verify that the participating candidate matches the registration record before assessment begins and after any interruption in supervision, using an issuer-approved identity document or independent attestation from a verified party, and shall pause if identity remains uncertain.

**Verification criteria.** Verification logs record candidate reference, verification method, UTC timestamps, and pass/pause outcomes for initial and post-break checks without storing identity document images or document numbers.

**Critical failure.** The assessor accepts assessment work following an unverified participant change or break in supervision without re-establishing candidate identity, or retains prohibited copies of identity documents.

*References:* KOS-CR.01

## KOS-IN.02 Disclosure of permitted assistance and authorship attribution

The assessor shall state all permitted reference materials, automation tools, collaboration rules, and support conditions prior to the attempt and shall distinguish the candidate's own decisions from actions performed by other individuals or automated systems, including delegated agents.

**Verification criteria.** Attempt records capture candidate acknowledgment of assessment conditions and trace each evaluated decision to the candidate's instruction, verification, or intervention while logging any permitted assistance used.

**Critical failure.** The assessor credits a decision made by an external helper or an unverified autonomous action as the candidate's independent operator judgment.

*References:* KOS-IN.03

## KOS-IN.03 Reasonable accessibility adjustments

The issuer shall provide an accessible process to request assessment accommodations and agree suitable adjustments with the candidate before affected tasks begin, permitting adaptations in timing, presentation, input modality, or support while preserving every assessed decision and identical grading criteria.

**Verification criteria.** Accommodation records document the barrier, agreed adjustment, observation plan preserving every required decision, and assessor confirmation of delivery during the attempt.

**Critical failure.** The issuer proceeds with an assessment despite failing to deliver an agreed accommodation that enables participation, or allows a support aide to make an assessed decision on the candidate's behalf.

*References:* 2.27, KOS-AS.05

## KOS-IN.04 Fair handling of suspected integrity irregularities

The assessor shall pause affected tasks upon observing a suspected integrity irregularity, preserve relevant observations, afford the candidate an opportunity to explain before grading, exclude evidence whose origin or integrity remains unresolved, and apply standard grading rules to the remaining verified evidence.

**Verification criteria.** An integrity incident record separates objective observations from hypotheses, logs the candidate's explanation or declined opportunity, identifies excluded evidence with rationale, and applies Clause 10 grading rules to remaining valid evidence.

**Critical failure.** The assessor treats an automated anomaly flag alone as conclusive proof of misconduct or grades work whose authorship or integrity remains unresolved.

*References:* KOS-AS.05, KOS-AS.06

## KOS-IN.05 Minimization and chain of custody for assessment evidence

The issuer shall collect only evidence necessary for grading and review, exclude secrets and unrelated personal data, protect original records against alteration, restrict access to named authorized personnel, and maintain traceable linkage on any review copy.

- (a) The issuer shall scope evidence capture strictly to artifacts required for grading, quality audit, and appeal review, excluding unrelated personal data and credentials.
- (b) The issuer shall preserve original assessment records with tamper-evident integrity protection.
- (c) The issuer shall enforce role-based access restricted to named personnel performing assigned duties and log every view, copy, export, or redaction.

**Verification criteria.** An evidence custody register records artifact origin, UTC collection time, integrity checksum, and custodian, paired with an access log recording identity, timestamp, and justification for every access or redaction event.

**Critical failure.** An original assessment observation is overwritten or altered, or an unredacted assessment record is disclosed to an unauthorized individual.

*References:* KOS-IN.06, KOS-AP.02

## KOS-IN.06 Defined retention and verified disposal of evidence and result records

The issuer shall notify candidates in writing prior to assessment of evidence retention purposes and durations, dispose of raw assessment evidence after the defined retention window, and separately retain the minimal result record without task material throughout the defined review period.

- (a) Prior to assessment, the issuer shall provide written notice in accessible form specifying what evidence will be collected, the purpose of retention, and exact disposal deadlines.
- (b) The issuer shall retain raw assessment evidence until 90 calendar days after delivery of the result notice or 30 calendar days after closure of the last related appeal, integrity inquiry, or correction, whichever is later, and shall securely delete all originals and copies within 7 calendar days thereafter.
- (c) Separate from raw task material, the issuer shall retain the minimal result record (decision, dated requirement findings, task variant and rubric versions, and assessor references, excluding raw task artifacts) for the duration of the result's validity interval plus any active appeal, suspension inquiry, or correction window, and for a minimum of 90 calendar days after expiry or final closure of any related review, whichever is later.

**Verification criteria.** A retention and disposal log links active appeals or reviews to hold flags, verifies secure deletion of raw evidence originals and copies within 7 calendar days of deadline expiry, and confirms that the retained minimal result record excludes raw task material.

**Critical failure.** The issuer destroys assessment evidence during an open appeal or correction review, retains raw task recordings beyond the 7 calendar day post-window disposal deadline, or fails to maintain the separated minimal result record across the required review period.

*References:* 2.29, 2.30, KOS-IN.05, KOS-CR.01, KOS-AP.01
