# MITRE ATT&CK mapping — Solaris Care Connect 360

ATT&CK describes adversary behavior; it is not a one-to-one vulnerability catalogue. The mappings below are hypothetical and conditional on the specified activity. They do not represent verified attacks or observed telemetry.

| STRIDE ID | Scenario | Candidate technique | Rationale and limitations |
|---|---|---|---|
| S1 | Credential phishing | [T1566 Phishing](https://attack.mitre.org/techniques/T1566/) | Social engineering to obtain access; delivery method unspecified |
| S2 | Unauthorized account creation | [T1136 Create Account](https://attack.mitre.org/techniques/T1136/) | Conditional on creation of accounts for continued access; identity platform unspecified |
| S3 | Stolen or forged access token | [T1550.001 Application Access Token](https://attack.mitre.org/techniques/T1550/001/) | Applies to reuse of stolen application token, not token forgery itself |
| I1 | SQL injection in public-facing API | [T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) | Applies if exploitation of public API obtains access |
| E1 | Patient-to-doctor escalation | No direct mapping established | Authorization flaw alone does not establish a specific technique; [T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/) only if valid accounts are actually abused |
| E3 | SQL injection with excessive DB privileges | No separate technique established | T1190 may describe the initial public exploit; no evidence of stored procedures or persistence |
| D1 | Network-layer DDoS | [T1498 Network Denial of Service](https://attack.mitre.org/techniques/T1498/) | Conditional on network resource flooding; application-layer failure has different behavior |
| I2 | Excessive data return | No direct mapping established | Data exposure weakness; further adversary behavior would be needed |
| T2 | Prescription tampering | No direct mapping established | Clinical authorization/integrity scenario; no observed technique |
| R1 | Prescription approval denial | No direct mapping established | Accountability gap; not an ATT&CK tactic by itself |
| R5 | Insider export with missing auditing | [T1567 Exfiltration Over Web Service](https://attack.mitre.org/techniques/T1567/) (conditional) | Only if an external web-service transfer occurs; an export alone is not sufficient |

## Example conceptual sequence

```mermaid
flowchart LR
    A["S1: phishing"]
    B["Potential valid-account abuse"]
    C["Potential excessive record access"]
    D["Conditional external web-service exfiltration"]
    A --> B --> C --> D
```

S2, S3 and R5 are unscored; all eight scored risks are explicitly represented, including cases with no defensible direct technique mapping. This review uses the linked Enterprise technique pages. See the [control mapping](control-mapping.md) for proposed safeguards.
