# Risk register — Solaris Care Connect 360

Eight risks were scored in the original exercise. The remaining 23 STRIDE scenarios are unscored and are not included in the distribution. Ratings are qualitative workshop estimates, not measured breach probabilities. They should be reassessed against design and test evidence before acceptance.

## Method and risk matrix

Likelihood (L) ranges from 1, rare, to 5, almost certain under the scenario assumptions. Impact (I) ranges from 1, limited, to 5, potentially severe harm to confidentiality, clinical integrity, patient safety or availability. Score = L × I. Bands: Low 1–4; Medium 5–9; High 10–15; Critical 16–25. The bands are inherited from the exercise, not regulatory thresholds.

| Likelihood | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 |
|---|---|---|---|---|---|
| 5 | 5 (Medium) | 10 (High) | 15 (High) | 20 (Critical) | 25 (Critical) |
| 4 | 4 (Low) | 8 (Medium) | 12 (High) | 16 (Critical) | 20 (Critical) |
| 3 | 3 (Low) | 6 (Medium) | 9 (Medium) | 12 (High) | 15 (High) |
| 2 | 2 (Low) | 4 (Low) | 6 (Medium) | 8 (Medium) | 10 (High) |
| 1 | 1 (Low) | 2 (Low) | 3 (Low) | 4 (Low) | 5 (Medium) |

## Scored threats

| ID | Threat | Likelihood | Impact | Risk Score | Priority |
|---|---|---|---|---|---|
| I1 | SQL injection — data breach | 4 | 5 | 20 | Critical |
| S1 | Credential phishing | 4 | 4 | 16 | Critical |
| E3 | SQL injection to database administrator access | 3 | 5 | 15 | High |
| I2 | Excessive data return | 4 | 3 | 12 | High |
| E1 | Patient-to-doctor escalation | 3 | 4 | 12 | High |
| T2 | Prescription tampering | 2 | 5 | 10 | High |
| D1 | DDoS attack | 3 | 3 | 9 | Medium |
| R1 | Prescription approval denial | 2 | 3 | 6 | Medium |

## Rating rationale and treatment

| ID | Why this scenario matters | Suggested accountable function | Treatment |
|---|---|---|---|
| I1 | Public API access could expose clinical records if an unsafe query exists | Application engineering | Mitigate: secure queries first, WAF as defense in depth |
| S1 | Compromised accounts could expose records or privileged actions | Identity/security engineering | Mitigate: phishing-resistant MFA and session safeguards |
| E3 | Excessive DB privileges could amplify an injection impact | Database/platform engineering | Mitigate: least privilege and privilege monitoring |
| I2 | Responses containing unnecessary fields could expose personal data | API engineering | Mitigate: response minimization and authorization tests |
| E1 | A patient acting as a clinician could alter clinical workflows | Identity/application engineering | Mitigate: server-side RBAC and role tests |
| T2 | Unauthorized prescription changes could affect patient safety | Clinical product/application engineering | Mitigate: authorization, approvals, integrity and audit |
| D1 | Service interruption could delay access to information | Platform engineering | Mitigate: DDoS protection, quotas and recovery tests |
| R1 | Disputed approvals could undermine accountability | Clinical product/security engineering | Mitigate: protected approval audit evidence |

Suggested functions are illustrative rather than assigned people or operational commitments. All risks are open; implementation and residual risk are unverified. A score of 10 for T2 does not diminish the potential clinical severity of prescription manipulation. I1 and E3 are related attack conditions, not statistically independent losses.

## Distribution — eight scored risks

| Priority | Count |
|---|---|
| Critical | 2 |
| High | 4 |
| Medium | 2 |
| Low | 0 |

```mermaid
pie showData
    title Distribution of eight scored risks
    "Critical" : 2
    "High" : 4
    "Medium" : 2
    "Low" : 0
```

See [STRIDE register](stride-threats.md) and [control mapping](control-mapping.md) for traceability. No trend, accepted residual score or implementation status is inferred.
