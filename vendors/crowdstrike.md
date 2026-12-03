# CrowdStrike

**Detection tooling only.** Sells tooling that finds classical cryptography, but no PQC was found in the products themselves.

Category: Endpoint security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/crowdstrike.csv](../data/vendors/crowdstrike.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Falcon for IT

- **Crypto inventory**. Models: Falcon sensor-based endpoint visibility. Announced. How to get it: not stated.
  What to do: CrowdStrike lists post-quantum cryptography readiness as a Falcon for IT use case; ask CrowdStrike what it inventories and reports, and whether it covers network protocols as well as host files.
  **Claim check:** Page lists "post-quantum cryptography readiness" as a Falcon for IT use case, but publishes no PQC feature, algorithm or documentation, so it is a use-case bullet and not a shipped capability.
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
  Notes: Vendor solution brief (undated). Admins use AgileSec Fusion SOAR templates to schedule discovery that runs through the Falcon Agent. PDF text confirmed with pdftotext after WebFetch could not parse it.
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

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Falcon sensor (Windows, Linux, macOS)**: No PQC statement found. Sensor requirements (Dell repost, modified July 30, 2026) say TLS 1.2 or later on port 443; TLS 1.3 and key exchange groups not stated. Dell blocks curl (403); page confirmed by WebFetch. CrowdStrike sensor docs are in the customer console, not read. Ask CrowdStrike for sensor-to-cloud TLS library, groups and roadmap. [Source, third party](https://www.dell.com/support/kbdoc/en-us/000177899/crowdstrike-falcon-sensor-system-requirements)
- **Falcon sensor (Windows, Linux, macOS)**: NIST CMVP active-module search for vendor CrowdStrike returned no certificates, so no FIPS 140 validated module is attributed to the sensor or cloud. Sensor may use a platform or third-party module; not determined. Advanced search of historical and revoked lists not run. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search?SearchMode=Basic&Vendor=CrowdStrike&CertificateStatus=Active)
- **Falcon cloud platform (Console, API, cloud sink endpoints)**: No PQC statement found on public pages. Compliance page lists FedRAMP High and has no FIPS 140 module or quantum wording. TLS floor for sensor connections is TLS 1.2 per Dell repost. Console, API and trust documentation behind customer login was not read. Ask for TLS group support on console, API and cloud sink endpoints. [Source, vendor docs](https://www.crowdstrike.com/en-us/why-crowdstrike/crowdstrike-compliance-certification/)
- **Falcon Exposure Management**: Product page has no quantum, PQC or cryptographic wording. Falcon for IT is the CrowdStrike page that mentions crypto posture. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/exposure-management/)
- **Falcon Identity Protection**: Product page has no quantum, PQC, Kerberos, NTLM or TLS wording. No PQC statement found. Product detects on Kerberos, NTLM and LDAPS traffic; those protocols depend on Microsoft AD PQC support, not on Falcon. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/identity-protection/)
- **Falcon LogScale (Self-hosted)**: No PQC statement found. Docs say TLS follows the Mozilla Intermediate profile by default; example sets TLS\_PROTOCOLS=TLSv1.2,TLSv1.3. No key exchange group setting or PQC wording on the page. This is the older docs path; the current path (falcon-logscale-self-hosted/envar-tls\_server.html) resolves but its body was not readable. Cloud LogScale not covered. [Source, vendor docs](https://library.humio.com/deployment/configuration-tls.html)
- **Falcon Next-Gen SIEM**: Product page has no quantum, PQC, cryptographic or TLS wording. No PQC statement found for ingest or connectors. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/next-gen-siem/)
- **Falcon Cloud Security**: Product page has no quantum, PQC or cryptographic wording. No cloud crypto inventory feature found; third-party Marketplace tools cover discovery. [Source, vendor docs](https://www.crowdstrike.com/en-us/platform/cloud-security/)
- **Falcon platform release notes (Fall release 2025)**: Fall 2025 platform release press release has no quantum, PQC or cryptographic posture wording. Included as a check that no major release announced PQC. Later 2026 releases not reviewed in full. [Source, vendor announcement](https://crowdstrike.com/en-us/press-releases/crowdstrike-unveils-falcon-platform-fall-release-to-lead-cybersecurity-into-agentic-era)
