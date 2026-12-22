# Design notes and sources

These notes explain the draft. Only the numbered chapters define its requirements.

## Why classify the work?

Consider a buyer reviewing a quote. Summarising a supplied quote is different from looking up live supplier records. A system that can issue an order after the buyer confirms its exact terms introduces a further duty. A system that places orders within a budget while the buyer is away needs enforceable limits. A standing service that can change how it recovers from failure also needs supervision of those changes.

The same model could support all five tasks. Model size, hosting location and job title alone cannot tell a reviewer which powers the operator must control. The draft therefore asks what can happen, on whose authority, for how long and under which limits. Local hosting can affect data exposure without changing the power to act.

A class records a specific demonstration. A buyer who can constrain an autonomous purchasing job may still lack the professional knowledge to judge a supplier’s engineering calculations. The organization remains responsible for domain qualifications and access decisions.

## Sources and limits

- The [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) organizes risk management around Govern, Map, Measure and Manage. It informed the distinction between organizational responsibilities and observable operator decisions.
- The [UK government AI Playbook](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html) discusses meaningful human control and assurance. The draft asks what information and intervention opportunity a reviewer actually had.
- The [NIST NCCoE concept paper announcement on software agent identity and authority](https://www.nccoe.nist.gov/news-insights/new-concept-paper-identity-and-authority-software-agents) frames questions about delegation. It is exploratory work. Kestrel separately asks for evidence of who delegated which powers and how they can be withdrawn.

These references supply background. None establishes the six classes, endorses Kestrel or establishes equivalence to another framework.

## What needs testing?

The boundaries, critical failures, evidence windows, expiry rules and review deadlines are proposals. Pilot work should compare independent assessors on the same cases, report disagreements at each boundary, test accessible alternatives and measure the burden of producing evidence. Include both unsafe passes and unjustified refusals. Publish findings and limitations before ratification. A score on an existing course or quiz is no validation of these choices.
