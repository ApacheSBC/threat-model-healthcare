# STRIDE threat register — Solaris Care Connect 360

All 31 workshop scenarios are retained. The final column is the canonical scored priority for the eight risks in the [risk register](risk-register.md). The other 23 have **not been scored**; their original qualitative workshop labels are kept for traceability, not treated as formal risk ratings. TB identifiers refer to [trust boundaries](../diagrams/architecture.md). E4 assumes a containerised deployment; the hosting model is not confirmed.

## Spoofing

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| S1 | Credential Theft | Auth Service | Attacker obtains patient credentials via phishing | TB1/TB2 | High | Critical |
| S2 | Fake Doctor Accounts | Admin Portal | Attacker creates unauthorized doctor accounts | TB1/TB2 | Critical | Unscored |
| S3 | Token Forgery | API Gateway | API requests made with stolen/forged JWT tokens | TB1/TB2 | High | Unscored |
| S4 | MITM on Insurance | External API | Man-in-the-middle attack on insurance provider API | TB4 | Medium | Unscored |
| S5 | Lab Result Spoofing | Lab Integration | Fake lab results injected into system | TB4 | Critical | Unscored |

## Tampering

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| T1 | Record Modification | Patient Records | Unauthorized changes to patient medical records | TB2/TB3 | Critical | Unscored |
| T2 | Prescription Alteration | Rx Service | Changing drug dosages or medications | TB2/TB3/TB4 | Critical | High |
| T3 | Audit Log Tampering | Audit Service | Deleting or modifying audit trails | TB3 | High | Unscored |
| T4 | Claims Manipulation | Insurance API | Modifying insurance claim amounts | TB4 | High | Unscored |
| T5 | Vitals Data Tampering | Monitoring | Altering real-time vital signs data | TB2/TB3/TB4 | Critical | Unscored |

## Repudiation

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| R1 | Prescription Denial | Rx Service | Doctor denies approving a prescription | TB2/TB3 | High | Medium |
| R2 | Record Access Denial | Patient Records | Patient denies accessing their records | TB2/TB3 | Medium | Unscored |
| R3 | Permission Change Denial | Admin Dashboard | Admin denies changing user permissions | TB1/TB2/TB3 | High | Unscored |
| R4 | Claims Denial | Insurance API | Insurance denies receiving a claim | TB4 | Medium | Unscored |
| R5 | Data Export No Audit | Patient Records | Lack of audit trail for data exports | TB2/TB3 | High | Unscored |

## Information disclosure

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| I1 | SQL Injection | Patient Records | Patient records exposed via SQL injection | TB2/TB3 | Critical | Critical |
| I2 | API Over-exposure | API Gateway | API returns excessive data in responses | TB1/TB2 | High | High |
| I3 | Error Message Leakage | All Services | Error messages reveal system internals | TB1/TB2 | Medium | Unscored |
| I4 | Unencrypted Transit | All Services | Unencrypted data in transit | TB1/TB2/TB3/TB4 | Critical | Unscored |
| I5 | Backup Exposure | Document Storage | Backup files accessible without authentication | TB3 | Critical | Unscored |
| I6 | PHI in Logs | All Services | PHI leaked in application logs | TB2/TB3 | High | Unscored |

## Denial of service

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| D1 | DDoS | API Gateway | DDoS attack on API Gateway | TB1 | Critical | Medium |
| D2 | DB Exhaustion | Patient Database | Database exhaustion via expensive queries | TB3 | High | Unscored |
| D3 | Storage Exhaustion | Document Storage | Storage exhaustion via file uploads | TB3 | Medium | Unscored |
| D4 | Account Lockout | Auth Service | Account lockout attack on patient accounts | TB1/TB2 | High | Unscored |
| D5 | Resource Exhaustion | Rx Service | Resource exhaustion via prescription processing | TB2 | Medium | Unscored |

## Elevation of privilege

| ID | Threat | Component | Scenario | Boundary | Workshop label | Scored priority |
|---|---|---|---|---|---|---|
| E1 | Patient Escalation | Auth Service | Patient escalates to doctor privileges | TB1/TB2 | Critical | High |
| E2 | Doctor Escalation | Admin Dashboard | Doctor gains admin access | TB1/TB2 | Critical | Unscored |
| E3 | SQL Injection EoP | Patient Database | SQL injection leads to database admin | TB2/TB3 | Critical | High |
| E4 | Container Escape | Infrastructure | Container escape to host system | TB2 | Critical | Unscored |
| E5 | IDOR | Patient Records | IDOR allows access to other patients records | TB1/TB2/TB3 | High | Unscored |

