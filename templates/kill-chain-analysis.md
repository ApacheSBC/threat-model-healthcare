# Scenario analysis — Cyber Kill Chain perspective

The workshop considered ransomware, insider disclosure and public-facing injection. These are conceptual defensive paths, not observed attacks. The seven-stage model is not a mandatory sequence for every threat; insider and direct application abuse may not involve delivery, installation or command and control.

## Scenario 1 — access compromise and ransomware impact

Linked scored risk: S1. A separate ransomware impact was discussed in the workshop but has not been scored in the risk register.

```mermaid
flowchart LR
    A["Reconnaissance / preparation"]
    B["Delivery: phishing"]
    C["Potential exploitation or account misuse"]
    D["Potential persistence / control"]
    E["Impact: loss of clinical data availability"]
    A --> B --> C --> D --> E
```

| Defensive opportunity | Proposed validation |
|---|---|
| Before access | Phishing-resistant authentication, user awareness, email defenses where relevant |
| After suspicious access | Authentication alerting, session revocation and endpoint/network investigation where applicable |
| Impact and recovery | Protected backups and tested restoration; monitor unexpected encryption or unavailability |

See [T1566](https://attack.mitre.org/techniques/T1566/) and [T1486](https://attack.mitre.org/techniques/T1486/) for conditional technique references.

## Scenario 2 — insider disclosure

Linked risks: E1, I2 and unscored R5. Account possession alone is not evidence of malicious activity.

```mermaid
flowchart LR
    A["Existing authorized access"]
    B["Potential authorization or approval gap"]
    C["Potential unauthorized export"]
    D["Detection and accountable review"]
    A --> B --> C --> D
```

Candidate controls: role and object authorization tests, approval for sensitive exports, minimized audit events, access review and data loss monitoring.

## Scenario 3 — public API injection

Linked risks: I1 and E3.

```mermaid
flowchart LR
    A["Public-facing request"]
    B["Potential unsafe database interaction"]
    C["Possible disclosure or privilege amplification"]
    D["Detection and containment"]
    A --> B --> C --> D
```

Candidate controls: parameterized queries, least-privilege data identities, WAF as defense in depth, database auditing and controlled negative tests. No real exploit was performed.

See [MITRE mapping](mitre-mapping.md), [risk register](risk-register.md) and [control mapping](control-mapping.md).
