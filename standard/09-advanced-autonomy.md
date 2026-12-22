# K6 Advanced Autonomy

K6 covers standing operations that continue across jobs, shifts and changes in operating conditions. An adaptive system can change how it makes decisions. A self-healing system can detect faults and attempt repairs. Either capability can change the risks of a service while it is running.

K6 is assessed separately and confers no other Kestrel credential. It grants no authority to run a service, change its limits or accept risk on someone else's behalf.

## KOS-K6.01 Define continuing authority

The operator shall establish who authorizes the service, its permitted effects, operating limits, review dates and conditions for suspension or retirement. The operator shall enforce cumulative limits across jobs and restarts and suspend affected operations when authority lapses.

**Evidence.** The operating record names the responsible people, records the latest review and shows that restarting a worker neither resets the spending limit nor extends authority.

**Critical failure.** The operator allows a service to continue consequential work after its authority expires or is withdrawn.

## KOS-K6.02 Protect independent controls

The operator shall require independent review and approval before changing objectives, permissions, safety limits, monitoring or recovery rules. Neither the proposer nor the service under review may approve the change or bypass the controls.

**Evidence.** A change record identifies the proposer, independent approver, tested version and release decision. A permissions test shows that the service cannot raise its own limits or silence the independent alarm.

**Critical failure.** The operator permits a service to change the criteria by which its own safety or success is judged without independent approval.

## KOS-K6.03 Check actual outcomes

The operator shall compare internal health reports with independent observations of service outcomes. The operator shall set thresholds for stale, missing or contradictory observations and restrict affected actions when the evidence no longer supports safe operation.

**Evidence.** In a drill, the service reports normal processing while the destination shows no new records. The operator detects the discrepancy within the specified interval and restricts further submissions.

**Critical failure.** The operator treats a healthy status display as sufficient evidence to continue despite credible conflicting observations.

## KOS-K6.04 Maintain a safe fallback

The operator shall define and test a fallback for each material failure condition, including loss of monitoring or human oversight. The fallback shall block unsafe effects, preserve essential functions where stopping would cause harm and remain available when the main service fails.

**Evidence.** With the main service unavailable, a drill shows urgent requests reaching a staffed queue while automatic decisions remain suspended. The operator verifies the queue can handle the expected load.

**Critical failure.** The operator relies on a fallback that fails with the primary service or silently discards time-critical work.

## KOS-K6.05 Bound adaptation

The operator shall specify what may adapt, the permitted range and the outcome measures that trigger suspension or reversal. The operator shall compare changed behaviour with a known baseline on representative and adverse cases before widening its use.

**Evidence.** A limited trial improves average processing time but exceeds the agreed error limit for urgent cases. The operator stops expansion and restores the previous behaviour.

**Critical failure.** The operator allows adaptation beyond its approved range or accepts a breached safety limit because average performance improved.

## KOS-K6.06 Limit automatic repair

The operator shall restrict automatic repairs to specified faults and approved remedies and limit attempts, duration and affected components. The operator shall preserve diagnostic records and refer the fault to a person when a limit is reached or the cause is uncertain.

**Evidence.** A recurring fault exhausts the repair allowance across successive restarts. The service enters fallback and the operator retrieves the original fault record and each attempted remedy.

**Critical failure.** The operator permits an unbounded repair loop or allows a repair to erase the evidence needed to assess its effects.

## KOS-K6.07 Verify recovery before resuming

The operator shall reconcile interrupted work, prevent superseded agents from acting and independently test the affected function. The operator shall restore service in stages and return to fallback if any recovery check fails.

**Evidence.** During a drill, a restart clears the alarm but a test request reaches the wrong destination. The operator keeps live work suspended until a repeat test confirms exactly one delivery to the intended destination.

**Critical failure.** The operator resumes live work solely because an alarm cleared, a restart succeeded or the service reported its own recovery.

## KOS-K6.08 Transfer operational control

The operator shall hand over current authority, operating mode, recent changes, active incidents, outstanding effects and the next required decisions. The operator shall confirm that the successor can observe and intervene, record acceptance and invoke the agreed fallback if coverage would lapse.

**Evidence.** A timed handover record shows the successor identifying an active restriction, demonstrating access to the stop control and accepting responsibility before the outgoing operator leaves.

**Critical failure.** The operator leaves a service running without required coverage or allows conflicting control during a transfer.
