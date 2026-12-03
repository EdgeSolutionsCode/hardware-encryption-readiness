# Bitdefender

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Endpoint security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/bitdefender.csv](../data/vendors/bitdefender.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### GravityZone (portfolio-wide)

- **Other**. Models: Unified enterprise platform (endpoint, XDR, cloud console). Announced (August 3, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Ask Bitdefender which GravityZone components will get quantum-resistant cryptography, which algorithms and when; no shipping feature is documented.
  **Claim check:** Infosecurity Magazine's article quotes a Bitdefender executive saying GravityZone components will "transparently leverage quantum-resistant cryptography". The article names no algorithm, KEM, component or version and describes no shipping feature.
  Notes: The only public PQC statement is from Bitdefender's VP of Products, quoted in Infosecurity Magazine (August 3, 2026): the initial assessment phase across GravityZone is complete and relevant components are being enhanced to 'transparently leverage quantum-resistant cryptography'. No algorithms, components, versions or dates are given. Bitdefender's PQC-related blog posts from 2021 and 2022 describe research only, with no product features. The NIST CMVP validated-modules list has no certificate for Bitdefender. Announcement only, nothing shipping; no performance figure published.
  [Source, third party](https://www.infosecurity-magazine.com/news-features/how-cybersecurity-vendors-prepare/)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **GravityZone Business Security Enterprise / Endpoint security agent (BEST) (Bitdefender Endpoint Security Tools (BEST) for Windows 8.26.x)**: The release notes through BEST 8.26.12.687 (slow ring, December 2, 2026) do not mention post-quantum, ML-KEM or hybrid key exchange; the only TLS item is an SNI fix for SIEM telemetry in 8.26.11.678. The troubleshooting section references only TLS 1.2 for endpoint communication. [Source, vendor docs](https://www.bitdefender.com/business/support/en/77209-77540-windows-agent.html)
- **GravityZone Control Center (cloud console) (GravityZone Control Center, 6.70 to 6.78 monthly releases)**: The What's New posts for the May 2026 (v6.73), July, September and October 2026 releases list no PQC or cryptography changes and do not mention quantum, ML-KEM or Kyber. [Source, vendor docs](https://www.bitdefender.com/en-us/blog/businessinsights/whats-new-in-gravityzone-may-2026)
- **GravityZone Security Server (Security Server (multi-platform virtual appliance))**: The release notes index lists Security Server notes by title and does not mention quantum. The Security Server Multi-Platform release notes (https://www.bitdefender.com/business/support/en/77209-78253-security-server-multi-platform.html, newest version 6.3.7.1304) have no quantum, PQC, ML-KEM, FIPS or TLS text; their cryptography items are "Added support for Open SSL version 1.1.1t" and an SSH change that disables direct root SSH access. This row does not cover the GravityZone Administrator's Guide. [Source, vendor docs](https://www.bitdefender.com/business/support/en/77209-48453-release-notes.html)
- **GravityZone Extended Email Security (Extended Email Security (cloud SEG and API-based))**: The TLS Encryption document says outbound connections use Opportunistic TLS; it names no TLS version or key exchange group and does not mention PQC. Bitdefender's product page, datasheet PDF and April 15, 2026 launch announcement do not mention quantum. [Source, vendor docs](https://www.bitdefender.com/business/support/en/77209-1468054-tls-encryption.html)
- **GravityZone Full Disk Encryption (Full Disk Encryption add-on (manages BitLocker and FileVault))**: Product manages native OS encryption and 'utilizes AES-256 encryption'; FileVault noted as XTS-AES-128 with 256-bit key. Crypto comes from Microsoft and Apple, so any PQC or FIPS posture depends on the OS, not GravityZone. Symmetric ciphers only; no key-exchange or signature algorithm stated. No quantum or FIPS mention on page. [Source, vendor docs](https://techzone.bitdefender.com/en/security-layers/prevention/full-disk-encryption.html)
- **GravityZone XDR / MDR (Extended Detection and Response, MDR PLUS) (XDR, MDR PLUS, Security Data Lake)**: GravityZone platform page lists Business Security Enterprise, Extended Detection and Response and MDR PLUS tiers; no quantum, post-quantum or FIPS mention. No XDR/MDR-specific PQC page found. [Source, vendor docs](https://www.bitdefender.com/en-us/business/gravityzone-platform)
- **GravityZone PHASR (Proactive Hardening and Attack Surface Reduction) (PHASR standalone)**: PHASR content in May 2026 release notes has no cryptography changes; product page https://www.bitdefender.com/en-us/business/products/gravityzone-phasr contains no quantum text. [Source, vendor docs](https://www.bitdefender.com/en-us/blog/businessinsights/whats-new-in-gravityzone-may-2026)
- **GravityZone Cloud Workload Security / Security for Storage / Patch Management (Server, cloud workload and storage protection add-ons)**: No PQC reference was found. The Security for Storage and Patch Management product pages do not mention quantum. No dedicated Cloud Workload Security product page was found. [Source, vendor docs](https://www.bitdefender.com/en-us/business/gravityzone-platform)
- **Bitdefender FIPS 140 validation (GravityZone modules) (All GravityZone products)**: The NIST CMVP validated-modules list for vendor 'Bitdefender' shows 'No certificates match the search criteria' for active certificates. Bitdefender's certifications page lists no FIPS 140 item. The NIST result list is not linkable. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules)
