# Attack tree — unauthorized access to patient records

The goal is reached if any alternative path succeeds. This is a conceptual risk model, not an exploitation guide.

```mermaid
flowchart TD
    G["Unauthorized disclosure of patient records"]
    G -->|OR| SQL["I1: public API data access through SQL injection"]
    G -->|OR| PH["S1: stolen account credentials"]
    G -->|OR| ACCESS["E1 / E5 / I2: broken authorization or excessive response"]
    G -->|OR| INS["R5: unauthorized insider export with inadequate auditing"]
    SQL -->|Aggravating condition| DBA["E3: overprivileged database identity"]
    PH -->|Control gap| MFA["Authentication protection not verified"]
    ACCESS -->|Control gap| RBAC["Server-side role and object checks not verified"]
    INS -->|Control gap| AUD["Export auditing and monitoring not verified"]
```

| Path | Relevant risk IDs | Candidate controls |
|---|---|---|
| Injection | I1, E3 | Parameterized queries, least-privilege DB identity; WAF as an additional layer |
| Credential misuse | S1 | Phishing-resistant MFA, identity monitoring, training |
| Authorization failure | E1, I2, E5 | Server-side role/object authorization and response minimization |
| Insider export | R5 | Export approval, audit metadata and monitoring |

E5 and R5 are unscored workshop scenarios. No relative attack difficulty, detection probability or actual exploitation was measured. Physical access is excluded from scope. See [scored risks](../templates/risk-register.md) and [control mapping](../templates/control-mapping.md).
