# Stakeholder Analysis

**Document ID:** DOC-02-02  
**Version:** 1.0  
**Status:** Analytical baseline – assumptions pending validation  

> **Basis:** This analysis uses the assumed roles in `01-stakeholder-register.md`. It is a planning hypothesis, not the output of stakeholder interviews or an approved organisation chart.

## Stakeholder needs, influence and project impact

| ID | Primary decision / information need | Likely project impact | Engagement priority | Validation needed |
|---|---|---|---|---|
| `STK-01` | Scope, funding, delivery risk, readiness gates and risk acceptance | Can sponsor or defer major scope and governance decisions | Very high | Confirm sponsor authority, delegated approvals and decision thresholds |
| `STK-02` | Regulatory obligations, privacy operations, notices, rights and incident governance | Shapes compliance operating model and control ownership | Very high | Confirm statutory contact, DPO/SDF status, privacy governance and complaint ownership |
| `STK-03` | Legal interpretation, lawful grounds, retention exceptions, cross-border flows and contracts | Can change scope, legal holds, notices and release criteria | Very high | Obtain counsel review for each open legal question and approved legal-basis matrix |
| `STK-04` | Security architecture, incident response, access control, audit logs and resilience | Determines security acceptance criteria and implementation dependencies | Very high | Confirm entity-specific RBI cybersecurity chapter and incident-reporting obligations |
| `STK-05` | Platform constraints, integration sequencing, ownership, non-functional requirements | Drives feasibility, estimates and release dependencies | Very high | Validate current systems, environments, vendors, APIs and architecture |
| `STK-06` | Target architecture, interfaces, data contracts and exception handling | Converts business requirements into implementable design options | High | Confirm architecture authority and technical constraints |
| `STK-07` | Lending, underwriting, KYC, branch and servicing process fit | Drives process adoption and operational exception design | High | Validate real process steps, volumes, roles and existing SOPs |
| `STK-08` | Intake, case triage, customer communications, timelines and escalation | Determines rights/grievance workflows and service metrics | High | Validate current case-management workflow and applicable external escalation route |
| `STK-09` | Testability, test data, test coverage, defects and exit evidence | Controls validation quality and release recommendation | High | Confirm test environment, test accounts, acceptance authorities and evidence rules |
| `STK-10` | Data exchange, purpose limitation, access boundaries, incident and contract controls | External dependencies may block integrations or evidence | Medium–high | Identify each legal entity and determine separately whether it is a regulated lender, CIC, agent, processor, service provider or other counterparty; confirm agreements, APIs and data locations |
| `STK-11` | Clear notices, understandable choices, accessible channels, withdrawal and rights journeys | Customer comprehension and trust affect adoption and control effectiveness | High | Conduct actual borrower research and accessibility / language testing before design approval |
| `STK-12` | Risk posture, material decisions, major spend and assurance evidence | Provides oversight and escalation route | Medium–high | Confirm committee mandate, reporting format and meeting cadence |

## Analysis conclusions

1. Legal, Compliance, Security, IT and the proposed Executive Sponsor are high-influence roles and should be involved before baselining controls or accepting residual risk.
2. Lending Operations and the GRO are process owners whose input is needed to validate feasibility; the proposed design should not be treated as operationally validated until this occurs.
3. Borrower / Data Principal needs must be incorporated into notices, preference controls and rights workflows. A future research sample and consented usability sessions are still required.
4. LSP, KYC, CIC and technology-vendor dependencies should be decomposed into named legal entities and contract / interface owners during real discovery.
5. This analysis does not confirm actual reporting lines, role appointments, decision rights or engagement outcomes.
