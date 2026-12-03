# Tenable

**Detection tooling only.** Sells tooling that finds classical cryptography, but no PQC was found in the products themselves.

Category: Security tools.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/tenable.csv](../data/vendors/tenable.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Can't be upgraded

- **Nessus (Nessus on Windows 32-bit and macOS 13)**: End of life; will not get TLS. Move the Nessus scanner from Windows 32-bit or macOS 13 to a supported 64-bit OS; Tenable recommends credentialed network scans for 32-bit Windows hosts. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/nessus/2025.htm) · [KB or guide](https://docs.tenable.com/pdfs/EOL/nessus-agent-windows-32-bit-eos.pdf)
- **Nessus Agent (Tenable Agent on Windows 32-bit and macOS 13)**: End of life; will not get TLS. Replace Tenable Agent installs on Windows 32-bit or macOS 13 with supported 64-bit or newer OS versions; Tenable recommends credentialed network scans for 32-bit Windows hosts. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/agent/2026.htm) · [KB or guide](https://docs.tenable.com/pdfs/EOL/nessus-agent-windows-32-bit-eos.pdf)
- **Tenable Core (Tenable Core with CentOS 7)**: End of life; will not get Other. Replace Tenable Core with CentOS 7 with the latest version of Tenable Core (Oracle Linux 8 base) from the Tenable downloads page. [Source, vendor docs](https://docs.tenable.com/pdfs/EOL/tenable-core-CentOS-7.pdf)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Nessus

- **Crypto inventory**. Models: Plugin 277653 Remote Services Using Post-Quantum Ciphers; plugin 277650 Remote Services Not Using Post-Quantum Ciphers. How to get it: software update.
  What to do: To list which scanned services offer post-quantum ciphers, update the Nessus plugin feed and look for plugin 277653 (offers) and plugin 277650 (does not offer) in scan results.
  **Claim check:** Plugin titles say services are 'using' or 'not using' post-quantum ciphers, but the descriptions say the plugins only detect whether a service offers one, not whether it was negotiated.
  Vendor's wording: Post-quantum ciphers offered by remote services (specific algorithm names not stated on the page)
  Notes: Informational plugins, family General, published 12/08/2025. Page says Tenable makes no attempt to determine whether the service is hardened against a post-quantum attack. Plugin 277650 page (https://www.tenable.com/plugins/nessus/277650) gives the same dates and the not-offering wording. This is detection of other systems, not PQC in Nessus itself. Contradicts the vendor-level claim that plugins report PQC posture: they report only whether post-quantum ciphers are offered.
  [Source, vendor docs](https://www.tenable.com/plugins/nessus/277653) · [KB or guide](https://www.tenable.com/vulnerability-management-dashboards/post-quantum-cipher-analysis)
- **Crypto inventory**. Models: Plugin 277651 Post-quantum X509 Signature Algorithms. How to get it: software update.
  What to do: To find services that support post-quantum TLS signature algorithms, update the Nessus plugin feed and look for plugin 277651 in scan results.
  Vendor's wording: Post-quantum TLS signature algorithms supported by the remote service (names not stated on the page)
  Notes: Informational plugin, family General, published 12/08/2025. Detects remote service certificate and handshake signature support only.
  [Source, vendor docs](https://www.tenable.com/plugins/nessus/277651) · [KB or guide](https://www.tenable.com/vulnerability-management-dashboards/post-quantum-cipher-analysis)
- **Crypto inventory**. Models: Plugin 277652 Target Cipher Inventory. How to get it: software update.
  What to do: To get a machine-readable list of ciphers and algorithms per scan target, update the Nessus plugin feed and read the JSON attachment from plugin 277652.
  Vendor's wording: Ciphers and algorithms found during the scan, saved as JSON attachment
  Notes: Page is the source named in the vendor-level row but does not mention post-quantum, PQC or ML-KEM. Family General, version 1.5, published 12/08/2025, listed as updated 04/13/2026. It inventories ciphers and algorithms; judging them quantum-resistant is not stated.
  [Source, vendor docs](https://www.tenable.com/plugins/nessus/277652) · [KB or guide](https://www.tenable.com/vulnerability-management-dashboards/post-quantum-cipher-analysis)
- **Crypto inventory**. Models: Assessment scan setting Collect cryptographic inventory (Scan and Policy Settings, General, Crypto). How to get it: turn on a setting.
  What to do: Enable Collect cryptographic inventory in an Assessment scan (Nessus 10.12 guide), or run the Cryptographic Inventory scan template if you do not need it on every scan.
  Vendor's wording: JSON inventory of TLS and SSH quantum-resistant and vulnerable algorithms by service and cipher (names not listed on the page)
  Notes: Setting is Disabled by default per the page; the page is the Tenable Nessus 10.12 guide and does not state the first version that has it. Enabling it increases plugin output and database size. Tenable recommends the Cryptographic Inventory scan template for irregular use.
  [Source, vendor docs](https://docs.tenable.com/nessus/Content/AssessmentSettings.htm)
- **Crypto inventory**. Models: Cryptographic Inventory scan template. How to get it: turn on a setting.
  What to do: In Tenable Security Center, create a scan from the Cryptographic Inventory template and run it as its own scan; in Nessus, confirm the template appears in your version before relying on it.
  Vendor's wording: TLS and SSH cipher usage, including quantum-resistant and potentially vulnerable configurations (names not listed)
  Notes: Template wording is on the Security Center 6.10 page. The Nessus scan template list page (docs.tenable.com/nessus/10\_12/Content/ScanAndPolicyTemplates.htm) does not list a Cryptographic Inventory template, though the Nessus setting page refers to it; check your Nessus template list. Tenable recommends running it as a dedicated scan.
  [Source, vendor docs](https://docs.tenable.com/security-center/6_10/Content/ScanPolicyTemplates.htm)

### Tenable Security Center

- **Crypto inventory**. Models: Scan policy template: Cryptographic Inventory. How to get it: turn on a setting.
  What to do: Create a scan policy from the Cryptographic Inventory template in Tenable Security Center 6.10.x and run it as a dedicated scan.
  Vendor's wording: TLS and SSH cipher usage, JSON inventory by service and cipher
  Notes: Page header is the Security Center 6.10.x guide; the template is not tied to a version. Page uses the term quantum-resistant, not post-quantum, and names no algorithms. Tenable says to run it as a dedicated scan.
  [Source, vendor docs](https://docs.tenable.com/security-center/6_10/Content/ScanPolicyTemplates.htm)
- **Crypto inventory**. Models: Report template and dashboard: Post Quantum Ciphers Analysis. How to get it: turn on a setting.
  What to do: Import the Post Quantum Ciphers Analysis report template into Tenable Security Center and confirm plugins 277650, 277652 and 277653 appear in your repositories.
  Vendor's wording: Reports use of RSA and ECC and services that do or do not offer post-quantum ciphers (plugins 277652, 277653, 277650)
  Notes: Community-contributed template (author named on page). Page states no minimum Security Center version. Page text cites plugin 277652 in the chapter for services using post-quantum ciphers while its table lists 277653, so verify IDs.
  [Source, vendor docs](https://www.tenable.com/sc-report-templates/post-quantum-ciphers-analysis)

### Tenable Vulnerability Management

- **Crypto inventory**. Models: Dashboard: Post-Quantum Cipher Analysis. How to get it: turn on a setting.
  What to do: Import the Post-Quantum Cipher Analysis dashboard into Tenable Vulnerability Management and scan with plugins 277650, 277652 and 277653 enabled.
  Vendor's wording: Flags use of RSA and ECC and remote services that do or do not offer post-quantum ciphers (plugins 277650, 277652, 277653)
  Notes: Community-contributed dashboard. Page names no post-quantum algorithms and states no license requirement. Says Tenable makes no attempt to determine whether a service is hardened against a post-quantum attack.
  [Source, vendor docs](https://www.tenable.com/vulnerability-management-dashboards/post-quantum-cipher-analysis)
- **Crypto inventory**. Models: Scan template: Cryptographic Inventory. How to get it: turn on a setting.
  What to do: Use the Cryptographic Inventory scan template in Tenable Vulnerability Management to list SSL/TLS versions, cipher suites and certificates across your scan targets.
  Vendor's wording: SSL/TLS versions, cipher suites and digital certificates (no post-quantum wording on this page)
  Notes: Template description on this page does not mention quantum or post-quantum; the Security Center page for the same template does say quantum-resistant.
  [Source, vendor docs](https://docs.tenable.com/vulnerability-management/Content/Scans/Templates.htm)

### Tenable One

- **Crypto inventory**. Models: Cryptographic Inventory view (Tenable One Exposure Management Platform). How to get it: not stated.
  What to do: Ask your Tenable account team which license includes the Tenable One Cryptographic Inventory view, then open it in the platform to see services using post-quantum ciphers.
  **Claim check:** Says services using a PQC cipher have 'already moved to post-quantum protection' and that scanning keeps the 'quantum safe state'; the plugins only detect an offered cipher, and Tenable says it does not test hardening.
  Vendor's wording: Services using or not using post-quantum ciphers; TLS and SSH weaknesses; certificate expiry
  Notes: Source is a Tenable blog dated 08/28/2026, not product documentation. It names no minimum version or license. Describes inventory of other systems, not PQC in Tenable communications.
  [Source, vendor announcement](https://www.tenable.com/blog/why-a-cryptographic-inventory-is-key-for-addressing-the-quantum-computing-threat)

### Tenable Cloud Security

- **Crypto inventory**. Models: Tenable One Cloud Exposure: Network Endpoint properties (SSL/TLS PQC Support, SSL/TLS Key Exchange Groups, SSL/TLS Versions, SSL/TLS Cipher Suites). From Release 1.218. How to get it: not stated.
  What to do: In Tenable One Cloud Exposure (Release 1.218 or later) review the SSL/TLS PQC Support property on Network Endpoint profiles for your HTTPS endpoints.
  **Claim check:** Says Cloud Exposure 'now supports PQC compliance to mitigate future Harvest-Now-Decrypt-Later (HNDL) risk'; the release only adds endpoint properties that report what a server offers, names no compliance standard and mitigates nothing itself.
  Vendor's wording: PQC support and key exchange groups of HTTPS endpoints (names not stated)
  Notes: Release notes name the product Tenable One Cloud Exposure; whether it is the same as Tenable Cloud Security was not confirmed on a Tenable page. Detection of customer cloud resources, not PQC in Tenable transport.
  [Source, vendor docs](https://docs.tenable.com/release-notes/Content/cloud-exposure/2026-q3.htm)
- **Crypto inventory**. Models: Tenable One Cloud Exposure: built-in query Cloud Resources with Internet Exposure that are not PQC (Post Quantum Cryptography) ready. From Release 1.221. How to get it: not stated.
  What to do: Run the built-in query Cloud Resources with Internet Exposure that are not PQC (Post Quantum Cryptography) ready in Tenable One Cloud Exposure.
  **Claim check:** Labels resources 'not PQC ready' without defining the test; the notes list only an SSL/TLS PQC Support property, and an offered PQC cipher does not show a PQC key exchange is negotiated.
  Vendor's wording: Internet-exposed cloud resources not PQC ready (criteria not stated)
  Notes: Same Q3 2026 release notes page. The criteria for PQC ready are not defined there.
  [Source, vendor docs](https://docs.tenable.com/release-notes/Content/cloud-exposure/2026-q3.htm)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Tenable OT Security (Tenable OT Security (docs now titled Tenable One OT Exposure))**: Searched the 2026 and 2025 OT release notes and web results for post-quantum, ML-KEM, Kyber, TLS 1.3 and OpenSSL; no hits. The OT 2025 notes are at docs.tenable.com/release-notes/Content/OT-security/2025.htm. Nessus-based PQC plugins are not described as covering OT assets. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/OT-security/2026.htm)
- **Tenable Identity Exposure (Tenable Identity Exposure on-premises and SaaS)**: Searched 2026 on-premises and SaaS release notes for post-quantum, ML-KEM, Kyber and TLS 1.3; no hits. Adjacent fact: release 3.93.6 (10/30/2026) requires custom TLS certificates and their CA to use RSA keys of at least 2048 bits. SaaS notes at docs.tenable.com/release-notes/Content/identity-exposure/saas/2026.htm. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/identity-exposure/onprem/2026.htm)
- **Tenable Vulnerability Management (Tenable One Vulnerability Management (cloud) platform transport)**: Searched 2025 and 2026 release notes for post-quantum, ML-KEM, Kyber and TLS 1.3; no hits. Security Center docs say its link to Tenable One Vulnerability Management uses TLS 1.3, with no key exchange group named. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/vulnerability-management/2026.htm)
- **Tenable One (Tenable One Exposure Management Platform transport)**: Searched the 2026 Exposure Management release notes for post-quantum, ML-KEM, Kyber, TLS 1.3 and FIPS; no hits. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/exposure-management/2026.htm)
- **Nessus (Nessus 10.12 own communications (GUI/API, Tenable Agents, plugin update server))**: Page covers TLS versions only. No post-quantum, ML-KEM, X25519 or hybrid statement. Scanner-to-manager traffic is not covered on this page. TLS 1.3 is the first requirement and Nessus 10.12 supports it. [Source, vendor docs](https://docs.tenable.com/nessus/10_12/Content/EncryptionStrength.htm)
- **Nessus (Nessus 10.12.0 OpenSSL 3.5 and FIPS 140-3 support)**: Release notes for 10.12.0 (04/23/2026) say Added support for OpenSSL 3.5 and FIPS-140.3. The notes do not say post-quantum groups are enabled. Nessus 10.10.0 (10/14/2025, 2025 notes) added enforcing TLS 1.3 via the ssl\_mode advanced setting. A fix in the 2026 notes says ssl\_cipher\_list did not control TLS 1.3 cipher suites. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/nessus/2026.htm)
- **Tenable Security Center (Security Center 6.10 server-client and scanner links)**: No post-quantum, ML-KEM or X25519 text on the page. Communications between Security Center and Nessus, Nessus Manager, Tenable One Vulnerability Management and Tenable Network Monitor are listed as TLS 1.3. In FIPS mode only NIST curves P-256, P-384, P-521 are allowed, so a hybrid group would be excluded unless validated. pqc\_key\_exchange is no because the page lists only classical TLS 1.2 and TLS 1.3 suites and NIST curves. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.tenable.com/security-center/6_10/Content/EncryptionStrength.htm)
- **Tenable Security Center (Security Center 6.9.0 OpenSSL 3.5 and 6.10.0 FIPS 140-3)**: 6.9.0 (08/13/2026) notes upgrade to OpenSSL 3.5; they say the OpenSSL 3.5 FIPS provider is undergoing FIPS 140-3 validation by NIST. The 6.10.0 (11/19/2026) notes say it supports FIPS 140-3 validated encryption; the two statements conflict, so check the certificate before relying on it. Claim check: The 6.10.0 notes say it 'supports FIPS 140-3 validated encryption' while the 6.9.0 notes say the OpenSSL 3.5 FIPS provider is still undergoing NIST validation, so validated status is not shown. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/security-center/2026.htm)
- **Nessus Agent (Tenable Agent 11.2.x (Nessus Agent) communications and OpenSSL 3.5)**: Release 11.2.0 (05/26/2026) says Added support for OpenSSL 3.5 and FIPS 140-3 compliance support. No PQC statement for agent traffic. No agent crypto inventory plugin support is documented in pages found. [Source, vendor docs](https://docs.tenable.com/release-notes/Content/agent/2026.htm)
- **Nessus (Nessus 10.8.x, 10.7.x and 10.6.x (End of Life))**: Older release: the product can update in place; the sources do not say whether a newer release has PQC. Lifecycle matrix lists these versions as End of Life. Policy for End of Life: no technical support, software updates or security patches. Tenable does not state PQC for any version; this row records only that EoL versions get no new builds. [Source, vendor docs](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-matrix.pdf) · [KB or guide](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-policy.pdf)
- **Nessus Agent (Tenable Agent 10.8.x, 10.7.x and 10.6.x (End of Life))**: Older release: the product can update in place; the vendor has announced no release with PQC. Lifecycle matrix lists these Agent versions as End of Life. Tenable does not state PQC for any Agent version; this row records only that EoL versions get no new builds. [Source, vendor docs](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-matrix.pdf) · [KB or guide](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-policy.pdf)
- **Tenable Security Center (Tenable Security Center 6.4.x (End of Life))**: Older release: the product can update in place; the sources do not say whether a newer release has PQC. Lifecycle matrix lists 6.4.x as End of Life. Tenable does not state PQC for any version. [Source, vendor docs](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-matrix.pdf) · [KB or guide](https://docs.tenable.com/pdfs/product-lifecycle-management/tenable-software-release-lifecycle-policy.pdf)
