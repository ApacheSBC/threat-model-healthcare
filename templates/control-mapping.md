# Proposed control mapping — Solaris Care Connect 360

These are recommendations for the fictional scenario, not implemented controls or evidence of compliance. NIST CSF 2.0 references are at category level and do not claim a complete subcategory mapping. All implementation and operating effectiveness statuses are **Unverified**.

## Control and verification matrix

| Risk ID | Proposed preventive control | Proposed detective/recovery control | NIST CSF 2.0 categories | Proposed acceptance evidence | Status |
|---|---|---|---|---|---|
| I1 | Parameterized queries; validate request shape; WAF as additional layer | Database activity monitoring and API alerting | PR.PS, DE.CM | Injection regression rejects unsafe input; code review; alerts generated from simulated events | Unverified |
| S1 | Phishing-resistant MFA where appropriate; session protection; security awareness | Suspicious authentication alerting and account recovery | PR.AA, PR.AT, DE.CM | Unauthorized login denied; MFA and recovery tested; synthetic sign-in alert | Unverified |
| E3 | Separate least-privilege DB identities; prohibit unnecessary admin grants | Database privilege change monitoring | PR.AA, DE.CM | Application identity cannot execute administrative operations; privilege change alerts | Unverified |
| I2 | Explicit response schema and object-level access checks | Sensitive field exposure monitoring | PR.DS, PR.PS, DE.CM | Role-specific response tests omit unauthorized fields; negative access tests | Unverified |
| E1 | Deny-by-default server-side role and object authorization | Access anomaly alerts and access reviews | PR.AA, DE.CM | Patient cannot perform doctor or admin operations; denied actions audited | Unverified |
| T2 | Clinical role checks, validation, approval controls and integrity checks | Tamper-resistant change history; clinical review and recovery procedure | PR.AA, PR.DS, DE.CM, RC.RP | Unauthorized prescription changes rejected; authorized change produces attributed audit event | Unverified |
| D1 | Rate limits, upstream DDoS protection and resource quotas | Availability monitoring and service recovery procedures | PR.IR, DE.CM, RC.RP | Authorized load test in isolated environment; alerts and recovery criteria demonstrated | Unverified |
| R1 | Attributed approval event, protected logging and trusted timing | Audit access review and integrity verification | PR.DS, DE.CM | Approval events include actor, action, object reference, outcome and timestamp; no raw clinical payload | Unverified |

## Proposed roadmap

| Phase | Priorities and rationale | Completion criterion |
|---|---|---|
| 0–30 days (proposed) | I1 and S1: secure query review, authentication design; E3: DB privilege inventory | Accepted design and targeted negative test evidence |
| 30–90 days (proposed) | E3, I2, E1, T2: least privilege, minimal responses, role/clinical workflow validation | Negative tests, attributable audit events and control review |
| 90–180 days (proposed) | D1, R1: availability and audit integrity; exercise recovery and monitoring | Isolated resilience tests, monitoring and audit integrity evidence |

The phases are relative planning examples, not dates, promised work, actual controls or acceptance of unscored risks. Patient-safety concerns such as T2 should be escalated if new evidence changes prioritization. The other 23 scenarios require separate assessment before real-world risk acceptance.

## Reference

[NIST Cybersecurity Framework 2.0](https://doi.org/10.6028/NIST.CSWP.29) — category-level alignment for proposed safeguards, detection and recovery.
