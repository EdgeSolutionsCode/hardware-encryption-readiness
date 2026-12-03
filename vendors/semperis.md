# Semperis

**No public position found.** No PQC feature, plan or detection tooling found in public sources.

Category: Identity.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/semperis.csv](../data/vendors/semperis.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **All Semperis products (company-wide)**: No Semperis statement on PQC, quantum-safe, ML-KEM or ML-DSA was found on semperis.com, including the homepage, /trust/, /semperis-faq/ and /identity-resilience-platform/. DSP/ADFR admin guides and release notes are not publicly available. Support lifecycle (not PQC-specific): Standard Support Plan (December 2025, https://www.semperis.com/fr/wp-content/uploads/legal/service-levels-standard.pdf p.10) says support covers only the current Major Version (n) and n-1, for two years from release; no PQC-related platform or version exclusion published. [Source, vendor docs](https://www.semperis.com/)
- **Directory Services Protector (DSP)**: Product page lists ITDR, AD replication-stream monitoring, rollback, SIEM forwarding to Splunk/Sentinel, web UI and PowerShell module; no mention of cryptography, TLS, FIPS or post-quantum. Admin guide/release notes not found publicly (docs host did not resolve). Transport crypto for agent/console/SIEM links is not documented publicly. [Source, vendor docs](https://www.semperis.com/directory-services-protector/)
- **Directory Services Protector (DSP)**: DSP does not claim to detect or inventory PQC use in other systems; no crypto-inventory feature on product page. [Source, vendor docs](https://www.semperis.com/directory-services-protector/)
- **Active Directory Forest Recovery (ADFR)**: Page states forest backups sent to Azure Blob/AWS S3 are 'AES-256-encrypted cloud storage'. AES-256 is classical symmetric crypto, not a PQC algorithm; no post-quantum or FIPS mention on page. The /solutions/active-directory-backup-recovery/ page has no encryption detail. AES-256 is a bulk cipher only; the vendor does not state how backup keys are established or wrapped, so this says nothing about post-quantum readiness. Vendor makes no quantum-safe claim. [Source, vendor docs](https://www.semperis.com/active-directory-forest-recovery/)
- **Active Directory Forest Recovery (ADFR)**: No public statement of TLS version or key-exchange algorithms for ADFR agent/management/cloud-upload links; no PQC or hybrid key exchange mention. [Source, vendor docs](https://www.semperis.com/active-directory-forest-recovery/)
- **Disaster Recovery for Entra Tenant**: Page states 'Triple encrypted backup contents using FIPS 140-3 Level 3 Hardware Security Module-based data encryption' and customer-managed keys ('bring your own'). Algorithms not named; no post-quantum mention. HSM-based key storage may limit crypto swap but this is not stated. The FIPS 140-3 HSM claim covers classical data encryption; the vendor makes no quantum-safe claim and names no key-wrapping algorithm, so it does not establish post-quantum readiness. [Source, vendor docs](https://www.semperis.com/entra-id/)
- **Recovery for Okta**: Page cites PCI DSS 4.0, SOC2, NIST, ISO 27000 compliance only; no encryption algorithm, FIPS or PQC mention. [Source, vendor docs](https://www.semperis.com/recovery-okta/)
- **Lightning Platform (incl. Lightning Intelligence)**: Platform page has no encryption, FIPS, cryptography or PQC content. [Source, vendor docs](https://www.semperis.com/lightning/)
- **Ready1**: Page mentions 'Built-in NIST guidelines' (framework reference, not FIPS validation) and 'Secure, de-coupled credentials'; no encryption algorithm or PQC mention. [Source, vendor docs](https://www.semperis.com/ready1/)
- **Purple Knight (Community 4.2 / 5.1 (as listed on product page))**: Free AD/Entra ID/Okta assessment tool (232+ IoEs/IoCs). Page and docs welcome page (https://docs.purple-knight.com/community/welcome.htm) do not mention PQC or crypto; it does not claim to detect PQC in other systems. Whether any indicator covers weak crypto (e.g. RC4) is not confirmed. [Source, vendor docs](https://www.semperis.com/purple-knight/)
- **Forest Druid (2.0.30 (per product page))**: Community Tier 0 attack-path discovery tool; no encryption, FIPS or PQC mention. [Source, vendor docs](https://www.semperis.com/forest-druid/)
- **Delegation Manager for AD**: Solution page has no encryption, TLS, FIPS or PQC mention. [Source, vendor docs](https://www.semperis.com/solutions/delegation-manager/)
- **Migrator for Active Directory**: Solution page has no encryption, FIPS or PQC mention. [Source, vendor docs](https://www.semperis.com/solutions/active-directory-migration-consolidation/)
- **Cohesity Identity Resilience, powered by Semperis (joint offering)**: Press release mentions 'secure, immutable backups' and Zero Trust; no encryption algorithm, FIPS or PQC mention. [Source, vendor docs](https://www.semperis.com/press-release/cohesity-semperis-offering-unifies-data-identity-resilience/)
