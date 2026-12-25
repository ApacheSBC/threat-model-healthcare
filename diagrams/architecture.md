# Solaris Care Connect 360 — architecture and scope

This is a logical model of the fictional workshop platform, not a deployed system. Components and data flows below represent design assumptions from the original exercise. The storage and transport protections described are design intentions, not verified implementations.

See the [high-level architecture diagram](architecture2.md), [context DFD](dfd-level0.md) and [logical DFD](dfd-level1.md).

## System components

| Layer | Components | Responsibilities |
|---|---|---|
| User interfaces | Patient mobile app, doctor portal, admin dashboard | Patient access, clinical workflows, administration |
| API/identity | API gateway, authentication service | Routing, authentication, sessions; intended MFA and rate limiting |
| Application | Patient records, prescription, messaging, vitals monitoring | Process records, prescriptions, communications and observations |
| Data | PostgreSQL, document storage (S3), Redis | Clinical/identity records, medical documents, session/cache data |
| External integrations | Insurance provider, pharmacy network, laboratory | Claims and eligibility, prescriptions, incoming results |

Audit events are a logical cross-cutting function; the DFD depicts a logical audit store without assuming a separate deployed database. The lab-to-platform route is shown as inbound, as described in the original exercise. The exact integration implementation and network topology are unknown.

## Trust boundaries

| ID | Boundary | Data crossing | Design intention to verify |
|---|---|---|---|
| TB1 | External users ↔ API gateway | Authentication, requests, records and notifications | TLS, rate control, authenticated requests |
| TB2 | API/identity ↔ application services | Authorised requests, identity claims | Service identity and server-side authorization |
| TB3 | Application/identity ↔ data stores | Health information, documents, sessions, audit metadata | Private access, least privilege, encrypted transport/storage |
| TB4 | Application ↔ external integrations | Claims, prescriptions, lab and pharmacy responses | Authenticated connections, validation, minimal data exchange |

## Scope and assumptions

- Patient, clinician and administrator are distinct roles. Exact permissions and tenancy rules have not been supplied.
- The workshop scenario assumed approximately 50,000 patient records; no real records are used.
- Physical security, vendor internal systems, penetration testing, detailed deployment architecture and regulatory compliance certification are outside this review.
- Patient safety, confidentiality, data integrity and availability are impact considerations. No actual breach probability or operational readiness is claimed.
