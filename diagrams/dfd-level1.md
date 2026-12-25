# Level 1 data-flow diagram — logical processes

```mermaid
flowchart TB
    subgraph E["External users"]
        P["Patient"]
        D["Doctor"]
        A["Administrator"]
    end
    subgraph API["API and identity"]
        GW["1.0 Gateway and administration"]
        AUTH["2.0 Authentication and sessions"]
    end
    subgraph B["Application processes"]
        PR["3.0 Patient records"]
        RX["4.0 Prescriptions"]
        MSG["5.0 Messaging"]
        VIT["6.0 Vitals and lab processing"]
        AUD["7.0 Audit events"]
    end
    subgraph DS["Logical data stores"]
        DB[("D1 PostgreSQL records and users")]
        DOC[("D2 Document storage")]
        CACHE[("D3 Redis session/cache")]
        LOG[("D4 Audit metadata")]
    end
    subgraph EX["External integrations"]
        INS["Insurance"]
        PH["Pharmacy"]
        LAB["Lab systems"]
    end
    P <-->|TB1 credentials, requests, responses| GW
    D <-->|TB1 credentials, clinical data| GW
    A <-->|TB1 admin requests and results| GW
    GW <-->|Identity validation and session claims| AUTH
    AUTH <-->|TB3 user verification| DB
    AUTH <-->|TB3 session state| CACHE
    GW <-->|TB2 record requests| PR
    GW <-->|TB2 prescription requests| RX
    GW <-->|TB2 messages| MSG
    GW <-->|TB2 vital requests| VIT
    PR <-->|TB3 clinical records| DB
    PR <-->|TB3 medical documents| DOC
    RX <-->|TB3 prescription records| DB
    MSG <-->|TB3 session and message cache| CACHE
    VIT <-->|TB3 vitals and lab records| DB
    GW -->|Access and admin events| AUD
    PR -->|Record access and change events| AUD
    RX -->|Approval and change events| AUD
    AUD -->|TB3 minimal event metadata| LOG
    PR <-->|TB4 claims and eligibility| INS
    RX <-->|TB4 prescription and status| PH
    LAB -->|TB4 incoming test results| VIT
```

## Data classification and handling intentions

| Data | Sensitivity | Intended handling |
|---|---|---|
| Patient records, documents, vitals, prescriptions | Restricted healthcare information | Confidential transport and storage; access authorization; log event metadata not clinical contents |
| Login credentials | Restricted authentication material | TLS in transit; passwords stored as salted slow hashes, never logged |
| Session tokens | Restricted authentication material | TLS and appropriate protected storage; validate issuer, audience and expiry where applicable; never log raw tokens |
| Insurance and claims information | Restricted personal/financial information | Purpose-limited data exchange; authenticated external connection |
| Audit metadata | Sensitive operational information | Restricted access, tamper resistance; minimize identifying data and omit passwords, tokens and raw clinical contents |

These are proposed control expectations for the model, not findings about an implemented system. Data-store boxes are logical; the exact physical separation has not been supplied.
