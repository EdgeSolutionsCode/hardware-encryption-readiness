# Varonis

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Data security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/varonis.csv](../data/vendors/varonis.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Varonis Data Security Platform (SaaS)

- **Data at rest**. Models: Cloud platform / tenant. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: none announced.
  What to do: No customer action; encryption at rest is provider-managed and AES-256.
  Vendor's wording: AES-256 (enforced by cloud providers)
  Notes: Page says data at rest is encrypted with AES 256-bit by cloud service providers by default; keys in Azure Key Vault and AWS KMS. Symmetric AES-256 is not a lattice dependency; key wrapping is cloud-provider side.
  [Source, vendor docs](https://www.varonis.com/trust/security)

## Planned or in preview

### Varonis Data Security Platform (SaaS)

- **TLS**. Models: Cloud platform / tenant. Announced (vendor states plan, no date). Works in FIPS mode. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: No PQC shipped; ask Varonis for a target date for ML-KEM hybrid TLS and whether it will be a server-side update.
  Vendor's wording: none named; TLS 1.2 or later, RSA 3072+, ECDSA/ECDH NIST P-256+, AES-256-GCM
  Notes: Trust page FAQ literally says: "Post-quantum resistant ciphers (such as ML-KEM) are not yet widely supported for TLS by Azure and AWS and aren't yet available in Windows... Varonis is closely monitoring these developments and plans to adopt PQC when it is available and mature." No date given. Vendor states FIPS-compliant ciphers used 'where possible'. Classical asymmetric ciphers only today.
  [Source, vendor docs](https://www.varonis.com/trust/security)

## Can't be upgraded

- **Varonis Data Security Platform (on-prem) (DatAdvantage, DataPrivilege, Data Classification Engine, Automation Engine, DatAlert (v8.6.51 Common Criteria target))**: End of life; will not get TLS. Plan migration to Varonis SaaS; the self-hosted product reaches end of life by December 31, 2026 and will not be updated for PQC. [Source, vendor docs](https://www.commoncriteriaportal.org/files/epfiles/st_vid11336-st.pdf) · [Announcement](https://www.varonis.com/blog/why-were-going-all-in-on-saas)
- **Varonis Data Security Platform (self-hosted / on-prem) (All self-hosted versions (DatAdvantage, DatAlert, Data Classification Engine and related))**: End of life; will not get Other. Migrate to Varonis SaaS before December 31, 2026; the self-hosted product will not get PQC. [Source, vendor docs](https://www.varonis.com/blog/why-were-going-all-in-on-saas)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Varonis Data Security Platform (SaaS) (Collectors / probes (Windows and Kubernetes))**: Page says collector secrets go over TLS and Windows collectors add a per-collector key on top of TLS. No PQC statement specific to collectors; the vendor says Windows has no ML-KEM TLS yet, so collector TLS depends on the OS. Architecture page says on-prem Collectors open outbound connections and upload metadata to the Varonis cloud via the Kafka protocol; Collectors classify file contents locally. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.varonis.com/trust/security) · [KB or guide](https://www.varonis.com/trust/varonis-in-the-cloud)
- **Varonis DatAdvantage Cloud / Varonis for Microsoft 365, Salesforce and other SaaS (SaaS connectors)**: Page lists "Using only encrypted connectivity for data source access" as a customer practice; no connector-specific PQC wording. Connector TLS is negotiated with the monitored platform. [Source, vendor docs](https://www.varonis.com/trust/security)
- **Varonis Edge (perimeter telemetry) (Varonis Edge)**: The v1 product page URL gives a page-not-found error. The current datasheet says Varonis Edge analyzes VPN, DNS and web activity with data, email and Active Directory context; it names no crypto, no deployment requirements and no quantum content. Platform-wide PQC statement applies. Coverage page lists VPN/proxy/DNS sources it ingests (Fortinet, Palo Alto, Cisco, Zscaler etc.); that is log ingest, not product crypto. [Source, vendor docs](https://info.varonis.com/hubfs/Website_Reboot/Product_Datasheets/Product_Datasheet-Edge.pdf)
- **Varonis Athena AI / Atlas AI security (Athena AI, Atlas)**: Atlas AI Security is a current product (https://www.varonis.com/platform/atlas-ai-security, listed in site map). Athena AI does not appear in the current site product navigation. The Atlas AI Security page has no quantum, PQC, ML-KEM, TLS, encryption or FIPS text; Varonis's only PQC statement is platform-wide. [Source, vendor docs](https://www.varonis.com/trust/security)
- **Varonis Data Security Platform (Crypto-inventory capability)**: No Varonis CBOM or crypto discovery feature was found. Varonis sells data classification, not cryptographic inventory. [Source, vendor docs](https://www.varonis.com/trust/security)
- **Varonis Data Security Platform (SaaS and self-hosted) (Collector requirements and supported Windows Server versions)**: The Varonis "Collector requirements" help article is behind a MyVaronis sign-in, so this row does not cover it. No public Varonis documentation site was found. Public coverage page https://www.varonis.com/platform/coverage lists Microsoft Windows Server as a monitored source with no version list. No OS support list means no collector OS exclusions could be recorded. [Source, customer support portal](https://help.varonis.com/s/document-item?bundleId=use1735658964875&topicId=qfz1735138427255.html&_LANG=enus)
- **Varonis Data Security Platform (Version support policy)**: The Technical Support page has no version end-of-support policy text. The only public version end-of-life statement found is the self-hosted EOL by December 31, 2026. Third-party pages (Nasuni docs) say version 8.5 reached EOL in Q4 2024; not recorded as a vendor claim. [Source, vendor docs](https://www.varonis.com/resources/support)
