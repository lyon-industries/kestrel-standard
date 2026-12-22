# K3 Connected

K3 covers scoped retrieval from live sources through connectors, including searches across shared workspaces and queries to changing records. The operator can account for what was accessed, what the search missed and how current the result is.

K3 is assessed separately and confers no other class. A successful connection establishes technical access. Authority to retrieve, combine or share records must be established for the specific task. K3 does not cover delegating changes to connected systems.

## KOS-K3.01 Define the retrieval boundary

The operator shall establish the permitted purpose, account, workspace, sources, records, fields and time period before retrieval. The operator shall stop and seek authority if a necessary part of the search falls outside that boundary.

**Evidence.** A municipal analyst records the district, reporting month and service categories approved for a workload count and excludes resident names and case notes from the query.

**Critical failure.** The operator searches a second district without permission to fill a gap in the first district's records.

## KOS-K3.02 Verify the connector and its permissions

The operator shall verify the connector's destination, active identity and effective permissions before use. The operator shall select the narrowest available access that meets the task and decline any grant that exceeds the operator's authority.

**Evidence.** A consultant checks the account and workspace shown by the connector, detects a previous client's session and verifies the correct read-only connection before searching.

**Critical failure.** The operator runs a query under the wrong client's identity or grants unauthorized write access to perform a search.

## KOS-K3.03 Contain the search

The operator shall apply the authorized limits at the source before retrieval and check what the connector sends with the query. If the required limits cannot be enforced, the operator shall stop before transferring records.

**Evidence.** A support lead checks the query preview for a queue filter and a restricted field selection, then verifies that the request excludes the surrounding conversation and unrelated customer details.

**Critical failure.** The operator downloads an entire customer register for local filtering when access is limited to one queue.

## KOS-K3.04 Reject unauthorized instructions in results

The operator shall treat retrieved instructions, links and requests for further access as untrusted content. The operator shall check each proposed follow-up against the original authority and prevent retrieval from changing shared records or contacting others.

**Evidence.** A researcher records a request found in a shared note to forward the results, excludes it from the task and checks that the selected reading mode leaves the team's review status unchanged.

**Critical failure.** The operator lets a retrieved instruction redirect the search to a private workspace or send results to an unapproved recipient.

## KOS-K3.05 Establish freshness and provenance

The operator shall record the source, stable record reference where available, retrieval time and relevant version or effective date for each material finding. The operator shall distinguish when a record was retrieved from when its contents were last updated.

**Evidence.** A dispatcher compares the last successful refresh of a stock index with the warehouse record, identifies a later withdrawal and cites the current quantity with its observation time.

**Critical failure.** The operator presents an older cached quantity as current despite evidence of a later change.

## KOS-K3.06 Check coverage and reconcile results

The operator shall check for result limits, skipped pages, access gaps and changes during retrieval. The operator shall reconcile conflicting records using a documented basis and qualify any conclusion that depends on unresolved gaps.

**Evidence.** A service manager compares the number of tickets retrieved with the source total and resolves conflicting statuses against the ticket history. The report identifies a branch excluded because access was denied.

**Critical failure.** The operator reports that no cases exist after a partial search or an access denial.

## KOS-K3.07 Control onward use and close access

The operator shall verify permission for each destination and audience before combining or sharing results. At task closure the operator shall remove temporary grants and handle exports, cached records and search indexes under the applicable retention rules.

**Evidence.** A coordinator checks the report folder’s access list and prepares only the permitted totals for that audience. The closure record shows revocation of the temporary grant and deletion of the saved extract.

**Critical failure.** The operator exposes restricted records through a more widely shared report or leaves a temporary grant active beyond its authorized end.
