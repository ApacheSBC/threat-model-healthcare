# High-level architecture

Boundaries are logical, not verified network segments. See [boundary definitions](architecture.md).

```mermaid
flowchart TB
    subgraph U["External users"]
        P["Patient mobile app"]
        D["Doctor portal"]
        A["Admin dashboard"]
    end
    subgraph G["API and identity"]
        GW["API gateway"]
        AUTH["Authentication service"]
    end
    subgraph B["Application services"]
        PR["Patient records"]
        RX["Prescription service"]
        MSG["Messaging service"]
        VITAL["Vitals monitoring"]
        AUD["Logical audit function"]
    end
    subgraph DS["Data layer"]
        DB[("PostgreSQL")]
        S3[("Document storage")]
        REDIS[("Redis cache")]
        LOG[("Logical audit store")]
    end
    subgraph X["External integrations"]
        INS["Insurance APIs"]
        PHARM["Pharmacy network"]
        LAB["Lab results feed"]
    end
    P <-->|TB1| GW
    D <-->|TB1| GW
    A <-->|TB1| GW
    GW <--> AUTH
    GW <-->|TB2| PR
    GW <-->|TB2| RX
    GW <-->|TB2| MSG
    GW <-->|TB2| VITAL
    AUTH <-->|TB3| DB
    AUTH <-->|TB3| REDIS
    PR <-->|TB3| DB
    PR <-->|TB3| S3
    RX <-->|TB3| DB
    MSG <-->|TB3| REDIS
    VITAL <-->|TB3| DB
    PR --> AUD
    RX --> AUD
    GW --> AUD
    AUD -->|TB3| LOG
    PR <-->|TB4| INS
    RX <-->|TB4| PHARM
    LAB -->|TB4 inbound results| VITAL
```

Audit storage and integration transport are conceptual; no separate deployed audit database or verified mutual TLS is implied.
