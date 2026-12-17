# Non-Functional Requirements (NFR) Specification

**Document ID:** DOC-04-03  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

| NFR ID | Category | Non-Functional Requirement | Measurable Target | Linked `BR-*` |
|---|---|---|---|---|
| `NFR-01` | Cryptographic Security | Encrypt all personal data in transit (TLS 1.3) and at rest (AES-256 with KMS annual key rotation) per Rule 6. | 100% PII stores & APIs | `BR-07` |
| `NFR-02` | Access & Identity | Enforce RBAC, least privilege, mandatory MFA for internal/recovery portals, and quarterly access reviews. | 0 shared generic accounts | `BR-07` |
| `NFR-03` | High Availability | Consent Ledger, Rights Portal, and Breach SOAR must stay resilient so onboarding, opt-outs, and 6h/72h filings never stall. | >=99.9% uptime | `BR-02`, `BR-08` |
| `NFR-04` | Latency / UX Performance | Rule 3 Notice rendering and Consent Receipt API capture must not degrade *Aarohan QuickLoan* conversion. | <300 ms (P95) | `BR-01`, `BR-02` |
| `NFR-05` | Audit Log Retention | Retention controls must separately implement Rule 6(1)(e) for relevant security logs/personal data and Rule 8(3) for personal data, related traffic data and other processing logs for Seventh Schedule purposes, each for one year where applicable. Tamper-evident append-only storage is a proposed control, not an express universal statutory format. | one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes minimum | `BR-07` |
| `NFR-06` | Assurance & Resilience | Proposed assurance baseline: periodic vulnerability assessment, penetration testing and disaster-recovery exercises. Frequency, scope and evidence requirements must be confirmed against the applicable chapter of RBI 2026 NBFC cybersecurity Directions and the entity risk assessment. | RPO <=15 min; RTO <=4 hrs | `BR-07`, `BR-08` |
| `NFR-07` | Data Residency | Borrower/DLA data within the scope of RBI Digital Lending Directions para 13 shall be stored on servers in India. Where such data is processed outside India, the overseas copy shall be deleted and the data brought back to India within 24 hours. The proposed architecture places primary/replica/backup copies of in-scope datasets in India; `ap-south-1` is a design choice, not statutory wording. | In-scope data stored in India; overseas copy return/delete within 24h | `BR-09` |
| `NFR-08` | Accessibility & Script | Notices and Rights Portal must meet WCAG 2.1 Level AA and UTF-8 rendering for Eighth Schedule languages. | WCAG 2.1 AA; 4 Day-1 langs | `BR-01`, `BR-10` |
| `NFR-09` | Scalability | Consent & Rights services must absorb 3x peak festive lending volume without queue drops. | >=500 consent tx/sec | `BR-02`, `BR-09` |
| `NFR-10` | Configurability | Notice wording, purpose definitions, and retention periods must be metadata-driven without code redeployment. | Zero-code config updates | `BR-01`, `BR-10` |
