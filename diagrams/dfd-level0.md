# Level 0 data-flow diagram — context

```mermaid
flowchart LR
    P["Patient"] -->|Credentials, health data, requests| SC["Solaris Care Connect 360"]
    SC -->|Records, messages, notifications| P
    D["Doctor"] -->|Credentials, clinical updates, prescriptions| SC
    SC -->|Patient records, vitals, messages| D
    A["Administrator"] -->|Credentials, administration requests| SC
    SC -->|Administration results, audit summaries| A
    SC <-->|Claims and eligibility| INS["Insurance provider"]
    SC <-->|Prescriptions and status| PHARM["Pharmacy network"]
    LAB["Lab systems"] -->|Test results| SC
```

The six external entities are also represented in the [Level 1 DFD](dfd-level1.md). External integrations are trust boundary TB4; user interactions cross TB1. See [architecture](architecture.md).
