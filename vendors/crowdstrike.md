# CrowdStrike

**Detection tooling only.** Sells tooling that finds classical cryptography, but no PQC was found in the products themselves.

Category: Endpoint security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/crowdstrike.csv](../data/vendors/crowdstrike.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Falcon for IT

- **Crypto inventory**. Models: Falcon sensor-based endpoint visibility. Announced. How to get it: not stated.
  What to do: CrowdStrike lists post-quantum cryptography readiness as a Falcon for IT use case; ask CrowdStrike what it inventories and reports, and whether it covers network protocols as well as host files.
  **Claim check:** CrowdStrike's Falcon for IT page lists "post-quantum cryptography readiness" as a use case. The page names no PQC feature, algorithm or documentation.
  Notes: Public page lists post-quantum cryptography readiness as a supported use case and cryptographic posture as visibility data. No public detail on what is inventoried, which algorithms are flagged, or version. Feature docs not found publicly. Ask what Falcon for IT reports on crypto assets and whether it covers network protocols or only host files.
  [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/falcon-for-it/)

### Marketplace partner: SandboxAQ AQtive Guard for Falcon

- **Crypto inventory**. Models: Third-party sensor deployed via Falcon. How to get it: not stated.
  What to do: To inventory crypto assets on Falcon-managed hosts, install SandboxAQ AQtive Guard for Falcon from the CrowdStrike Marketplace (requires Falcon Prevent and Falcon Discover) and ask SandboxAQ how it reports quantum-vulnerable algorithms.
  Notes: Third-party product, not CrowdStrike. Listing says Falcon deploys and orchestrates AQtive Guard sensors to inventory keys, protocols and certificates on host file systems; requires Falcon Prevent and Falcon Discover. Listing does not mention PQC. Confirm PQC reporting with SandboxAQ.
  [Source, vendor docs](https://marketplace.crowdstrike.com/listings/sandboxaq-aqtive-guard-for-falcon/)

### Marketplace partner: Keyfactor AgileSec

- **Crypto inventory**. Models: Third-party sensor deployed via Falcon. How to get it: not stated.
  What to do: To discover quantum-vulnerable algorithms on Falcon-managed hosts, use Keyfactor AgileSec from the CrowdStrike Marketplace (requires Falcon Insight XDR and Falcon Prevent).
  Notes: Third-party product, not CrowdStrike. Listing is by Keyfactor (URL slug says infosec-global). Deploys AgileSec sensor across the Falcon footprint; requires Falcon Insight XDR and Falcon Prevent. Flags quantum-vulnerable algorithms and measures PQC readiness. Keyfactor brief says Fusion SOAR workflows run discovery through the Falcon agent.
  [Source, vendor docs](https://marketplace.crowdstrike.com/listings/infosec-global-agilesec-analytics/) · [KB or guide](https://www.keyfactor.com/wp-content/uploads/13598_Keyfactor_Crowdstrike-Solution-brief_New-Branding_V2_Digital.pdf)
- **Crypto inventory**. Models: Fusion SOAR integration brief. How to get it: not stated.
  What to do: To schedule AgileSec discovery runs, use the AgileSec Fusion SOAR templates described in Keyfactor's CrowdStrike solution brief; confirm Falcon Fusion SOAR is licensed.
  Notes: Vendor solution brief (undated). Admins use AgileSec Fusion SOAR templates to schedule discovery that runs through the Falcon Agent. PDF text confirmed.
  [Source, third party](https://www.keyfactor.com/wp-content/uploads/13598_Keyfactor_Crowdstrike-Solution-brief_New-Branding_V2_Digital.pdf)

### Marketplace partner: QIZ-1 (QIZ Security)

- **Crypto inventory**. Models: Cryptographic posture management. How to get it: not stated.
  What to do: To flag quantum-vulnerable cryptography without new agents, evaluate QIZ-1 from the CrowdStrike Marketplace and ask QIZ Security which Falcon data it uses.
  Notes: Third-party product sold through the Marketplace. Listing says it flags quantum-vulnerable cryptography and needs no new agents; it analyzes existing infrastructure and security telemetry. No Falcon integration or requirements described on the listing.
  [Source, vendor docs](https://marketplace.crowdstrike.com/listings/qiz1/)

### Partner integration: Encryption Consulting CBOM Secure

- **Crypto inventory**. Models: v1.1. How to get it: not stated.
  What to do: To build a crypto inventory from Falcon hosts, evaluate Encryption Consulting CBOM Secure v1.1, which imports Falcon host inventory and can run scans through Real Time Response; ask Encryption Consulting how it is sold.
  Notes: Third-party product. Imports Falcon host inventory and can deploy scans to hosts using CrowdStrike Real Time Response. Page shows PQC views by algorithm family. Not confirmed as a Marketplace listing.
  [Source, third party](https://www.encryptionconsulting.com/cbom-secure-v1-1/)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Falcon sensor (Windows, Linux, macOS)**: No public PQC statement was found. Sensor requirements (Dell repost, modified July 30, 2026) say TLS 1.2 or later on port 443; TLS 1.3 and key exchange groups are not stated. CrowdStrike sensor docs are in the customer console behind a sign-in. Ask CrowdStrike for sensor-to-cloud TLS library, groups and roadmap. [Source, third party](https://www.dell.com/support/kbdoc/en-us/000177899/crowdstrike-falcon-sensor-system-requirements)
- **Falcon sensor (Windows, Linux, macOS)**: The NIST CMVP active-module list has no certificate for vendor CrowdStrike, so no FIPS 140 validated module is attributed to the sensor or cloud. The sensor may use a platform or third-party module; which one is not confirmed. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search?SearchMode=Basic&Vendor=CrowdStrike&CertificateStatus=Active)
- **Falcon cloud platform (Console, API, cloud sink endpoints)**: No public PQC statement was found. Compliance page lists FedRAMP High and has no FIPS 140 module or quantum wording. TLS floor for sensor connections is TLS 1.2 per Dell repost. Console, API and trust documentation is behind a customer login. Ask for TLS group support on console, API and cloud sink endpoints. [Source, vendor docs](https://www.crowdstrike.com/en-us/why-crowdstrike/crowdstrike-compliance-certification/)
- **Falcon Exposure Management**: Product page has no quantum, PQC or cryptographic wording. Falcon for IT is the CrowdStrike page that mentions crypto posture. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/exposure-management/)
- **Falcon Identity Protection**: Product page has no quantum, PQC, Kerberos, NTLM or TLS wording. No PQC statement found. Product detects on Kerberos, NTLM and LDAPS traffic; those protocols depend on Microsoft AD PQC support, not on Falcon. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/identity-protection/)
- **Falcon LogScale (Self-hosted)**: The LogScale TLS deployment page cited (page created October 11, 2026) says "LogScale follows the Mozilla intermediate compatibility configuration by default when making requests and the LogScale cluster is internally using TLS" and that protocols and ciphers are set with TLS\_PROTOCOLS and TLS\_CIPHER\_SUITES; its example sets "TLS\_PROTOCOLS=TLSv1.2,TLSv1.3". The Self-Hosted 1.265-1.269.0 (GA) pages TLS\_SERVER (https://library.humio.com/falcon-logscale-self-hosted/envar-tls\_server.html), TLS\_CIPHER\_SUITES (https://library.humio.com/falcon-logscale-self-hosted/envar-tls\_cipher\_suites.html) and TLS\_PROTOCOLS say LogScale uses TLS "when serving the web interface, API, and internal API", "enabled by default if the keystore is provided". None of these pages has quantum, PQC, ML-KEM or Kyber text or a key-exchange group setting. Cloud LogScale is not covered by these pages. [Source, vendor docs](https://library.humio.com/deployment/configuration-tls.html)
- **Falcon Next-Gen SIEM**: Product page has no quantum, PQC, cryptographic or TLS wording. No PQC statement found for ingest or connectors. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/next-gen-siem/)
- **Falcon Cloud Security**: Product page has no quantum, PQC or cryptographic wording. No cloud crypto inventory feature found; third-party Marketplace tools cover discovery. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/cloud-security/)
- **Falcon platform release notes (Fall release 2025)**: Fall 2025 platform release press release has no quantum, PQC or cryptographic posture wording. Included as a check that no major release announced PQC. This row does not cover CrowdStrike releases after Fall 2025. [Source, vendor announcement](https://crowdstrike.com/en-us/press-releases/crowdstrike-unveils-falcon-platform-fall-release-to-lead-cybersecurity-into-agentic-era)
