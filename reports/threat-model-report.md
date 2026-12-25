# Threat model report — Solaris Care Connect 360

| Document | Detail |
|---|---|
| Revision | 2.0 — portfolio review |
| Revised | 25 December 2026 |
| Attribution | ApacheSBC — original DevSecAI threat modelling workshop case study |
| Scope | Fictional healthcare SaaS architecture, not a deployed system |
| Classification | Public educational case study |

## Executive summary

Solaris Care Connect 360 is a fictional healthcare platform used in a threat-modelling workshop. The exercise assumes approximately 50,000 patient records; no real patient data, production system, implementation testing or actual incident evidence is part of this repository.

The review identifies 31 hypothetical STRIDE scenarios. Eight have original likelihood and impact scores; 23 remain unscored. The eight scored risks have a corresponding proposed control and explicit future acceptance evidence. The following counts are limited to those eight.

| Priority | Count |
|---|---|
| Critical | 2 |
| High | 4 |
| Medium | 2 |
| Low | 0 |

## 1. Scope and methodology

- Scope: patient mobile app, doctor portal, admin dashboard, API/identity layer, patient records, prescriptions, messaging, vitals, data stores and external integrations.
- STRIDE identifies scenario threats; likelihood × impact priorities are inherited from the exercise. MITRE ATT&CK describes conditional adversary behavior, Cyber Kill Chain is used for conceptual scenarios, and NIST CSF 2.0 categories organize proposed controls.
- Out of scope: physical security, internal third-party systems, penetration testing, production deployment and compliance certification.
- Architecture and controls are model assumptions or recommendations. No verified breach probability or accepted residual risk is claimed.

## 2. Architecture and data flows

[High-level architecture](../diagrams/architecture2.md) describes the user, API/identity, application and data layers. [Boundary definitions](../diagrams/architecture.md) define TB1–TB4; [Level 0 DFD](../diagrams/dfd-level0.md) represents the six external entities, and [Level 1 DFD](../diagrams/dfd-level1.md) shows logical processes, stores and data classification.

## 3. Threat identification

| STRIDE category | Identified | Scored | Unscored |
|---|---:|---:|---:|
| Spoofing | 5 | 1 | 4 |
| Tampering | 5 | 1 | 4 |
| Repudiation | 5 | 1 | 4 |
| Information disclosure | 6 | 2 | 4 |
| Denial of service | 5 | 1 | 4 |
| Elevation of privilege | 5 | 2 | 3 |
| Total | 31 | 8 | 23 |

The [STRIDE register](../templates/stride-threats.md) preserves the original qualitative labels separately from scored priorities. A label on an unscored scenario is not a formal assessment. The [attack tree](../diagrams/attack-trees.md) explores alternative routes to unauthorized disclosure; the [ATT&CK mapping](../templates/mitre-mapping.md) and [scenario analysis](../templates/kill-chain-analysis.md) link relevant threats without implying real exploitation.

## 4. Prioritized risk assessment

| ID | Risk | Score | Priority |
|---|---|---:|---|
| I1 | SQL injection — data disclosure | 20 | Critical |
| S1 | Credential phishing | 16 | Critical |
| E3 | Database administrator privilege amplification | 15 | High |
| I2 | Excessive data return | 12 | High |
| E1 | Patient-to-doctor privilege escalation | 12 | High |
| T2 | Prescription tampering | 10 | High |
| D1 | DDoS | 9 | Medium |
| R1 | Prescription approval denial | 6 | Medium |

See [risk matrix, rating rationale and treatment](../templates/risk-register.md). The scores are not empirical and I1/E3 are related attack conditions, not independent loss estimates. The scenario includes a severe clinical integrity impact for T2; prioritization should be reassessed against evidence.

## 5. Proposed mitigation and verification

1. **I1:** Parameterized database queries and secure query regression tests; WAF is a complementary safeguard, not a substitute for source remediation.
2. **S1:** Phishing-resistant MFA, secure session design, awareness and authentication alerting; validate denial and recovery behavior.
3. **E3:** Least-privilege database identities and privilege monitoring; verify administrative commands are denied to application identities.
4. **I2/E1/T2:** Response minimization, server-side role/object authorization, clinical workflow validation and protected audit events.
5. **D1/R1:** Availability/response validation and attributable, protected approval evidence.

The [control matrix](../templates/control-mapping.md) assigns proposed acceptance evidence to all eight scored risks and includes a relative planning roadmap. No controls are asserted implemented or verified. Risk owners are hypothetical functions, not named people or commitments.

## 6. Residual risk and review

All eight scored risks remain open in this design exercise. The 23 unscored scenarios require assessment before enterprise acceptance; no final residual rating has been fabricated. A real review would require confirmed deployment architecture, role/tenancy requirements, asset and data inventories, control evidence, clinical safety review and risk-owner decisions.

The repository validation checks documentation consistency, not a running application's security. Review after material design changes or updated evidence. This case study is suitable as design-stage threat modelling evidence, not proof of production security or healthcare compliance.
