# Solaris Care Connect 360 — healthcare threat model

A design-stage security case study from the DevSecAI threat-modelling workshop. The hypothetical healthcare platform includes patient and doctor interfaces, an admin portal, clinical APIs, data stores and external insurance, pharmacy and laboratory integrations.

The scenario assumes 50,000 patient records. **No real patients, deployed healthcare system, actual security incidents or implemented controls are represented.**

[![Portfolio documentation validation](https://github.com/ApacheSBC/threat-model-healthcare/actions/workflows/validate.yml/badge.svg)](https://github.com/ApacheSBC/threat-model-healthcare/actions/workflows/validate.yml)

## Deliverables

| Artifact | Purpose |
|---|---|
| [Threat model report](reports/threat-model-report.md) | Executive summary, findings, scope, treatment and limitations |
| [Architecture](diagrams/architecture.md) · [diagram](diagrams/architecture2.md) | Logical system components and four trust boundaries |
| [Level 0 DFD](diagrams/dfd-level0.md) · [Level 1 DFD](diagrams/dfd-level1.md) | Context, logical processes, data stores, data flows and classification |
| [STRIDE register](templates/stride-threats.md) | All 31 original hypothetical threat scenarios |
| [Risk register](templates/risk-register.md) | Eight original scores, risk matrix and prioritization |
| [Attack tree](diagrams/attack-trees.md) · [scenario analysis](templates/kill-chain-analysis.md) | Conceptual attack alternatives and defensive opportunities |
| [ATT&CK mapping](templates/mitre-mapping.md) | Conditional behavior mapping, with unsupported mappings marked |
| [Control matrix](templates/control-mapping.md) | Proposed mitigations, NIST CSF 2.0 alignment and verification evidence |

## Scored risk distribution

31 scenarios identified; 8 scored; 23 unscored. The matrix applies only to the scored subset.

| Priority | Count |
|---|---|
| Critical | 2 |
| High | 4 |
| Medium | 2 |
| Low | 0 |

| Leading risk | Score | Proposed first treatment |
|---|---:|---|
| I1 — SQL injection | 20 | Parameterized queries; WAF as complementary defense |
| S1 — Credential phishing | 16 | Phishing-resistant MFA and session protection |
| E3 — Database administrator access | 15 | Least-privilege database identities |

All eight scored risks are open; actual implementation and residual risk are unverified.

## Validate

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The standard-library validation checks risk arithmetic, severity bands, matching counts, ID traceability, control coverage, relative documentation links and Mermaid fence structure. CI additionally renders every Mermaid diagram using a version-pinned CLI and uploads the rendered SVGs. Neither check assesses live infrastructure or certifies diagram semantics, control effectiveness or compliance. Reports from actual runs are available in [GitHub Actions](https://github.com/ApacheSBC/threat-model-healthcare/actions).

## Skills demonstrated

Secure-by-design reasoning, STRIDE classification, data-flow and trust-boundary modelling, qualitative risk scoring, conditional ATT&CK mapping, NIST CSF control selection, and testable security acceptance criteria. The methodology is transferable to application, cloud and AI security architecture, but this case study contains no AI system.

## References

- [MITRE ATT&CK Enterprise](https://attack.mitre.org/)
- [NIST Cybersecurity Framework 2.0](https://doi.org/10.6028/NIST.CSWP.29)
