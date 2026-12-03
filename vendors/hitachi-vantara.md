# Hitachi Vantara

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Storage.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/hitachi-vantara.csv](../data/vendors/hitachi-vantara.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### Company-wide (all products)

- **Other**. Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: none announced.
  What to do: No public PQC support or dates are published; ask Hitachi Vantara which products and versions will get PQC in TLS and IPsec, and keep AES-256 data-at-rest encryption enabled where available.
  Vendor's wording: None named
  Notes: Trust Center statement says Hitachi Vantara is monitoring PQC and evaluating PQC key exchange and signatures in TLS and IPsec 'where appropriate'. Relies on AES-256 for data at rest where applicable. Names no products, algorithms, versions or dates. PDF has no printed date.
  [Source, vendor docs](https://www.hitachivantara.com/content/dam/hvac/pdfs/legal/trust-center-pqc-statement.pdf)

### VSP One Block

- **Other · ML-KEM, ML-DSA, LMS**. Models: VSP One Block High End. Announced (November 2025). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Do not assume the Hitachi array supports PQC; the published PQC algorithms (ML-DSA, ML-KEM, LMS) are attributed to the Brocade Gen 8 SAN switch, so check Broadcom's Brocade Gen 8 and Fabric OS documentation for the switch.
  **Claim check:** Paper says the switch 'uses quantum-resistant algorithms' and lists ML-KEM, ML-DSA and LMS, but does not say which functions use ML-KEM for session key exchange, and the claim covers the Brocade switch, not the Hitachi array.
  Vendor's wording: ML-DSA, ML-KEM, LMS (stated for the Brocade Gen 8 SAN switch, not for the Hitachi array)
  Notes: Hitachi-hosted TechTarget/ESG paper (Nov 2025) on a Hitachi plus Broadcom Brocade Gen 8 solution. The PQC algorithms are attributed to the Brocade switch (Broadcom product, signed firmware). The paper does not say the Hitachi array itself supports PQC. Vendor-sponsored claim; no version, default or FIPS detail. No performance figure or hardware/software statement is published for PQC.
  [Source, vendor docs](https://www.hitachivantara.com/content/dam/hvac/pdfs/analyst-content/building-quantum-safe-san-for-enterprise-ai-era.pdf) · [Announcement](https://www.hitachivantara.com/en-us/partners/technology-alliance-partner/brocade)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **VSP One Block (VSP One Block High End)**: Hitachi eBook (c) 2025 markets a 'quantum-safe security architecture' with Brocade Gen 8: 256-bit encryption, Root of Trust across storage and SAN, FIPS 140-3 Level 2. No PQC algorithm, version or date is given for the Hitachi array. Marketing claim only. No performance figure or hardware/software statement is published for PQC. Claim check: Calls the Hitachi plus Brocade design 'quantum-safe' and 'quantum-resistant' citing 256-bit encryption and Root of Trust, but names no PQC key-exchange algorithm for the Hitachi array, so it should not be read as post-quantum ready. [Source, vendor docs](https://www.hitachivantara.com/content/dam/hvac/pdfs/ebook/brocade-gen-8-vsp-one-block-two-leaders-one-solution.pdf) · [Announcement](https://www.hitachivantara.com/en-us/partners/technology-alliance-partner/brocade)
- **VSP One Block (VSP One Block 20)**: FIPS 140-3 Level 1 cert #5086 (Hitachi Embedded Storage Manager Kernel Crypto API module), validated 10/23/2025, active. Lists no ML-KEM, ML-DSA, SLH-DSA, LMS or XMSS. No PQC found for the management software. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5086)
- **VSP One Block (VSP One Block 20)**: FIPS 140-3 Level 1 cert #5013 (Hitachi Storage Hybrid Firmware Encryption Module), validated 04/29/2025, active. Symmetric AES only; no PQC algorithm listed. Trust Center statement cites AES-256 for data at rest generally. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5013)
- **VSP One Block (VSP One Block 85)**: FIPS 140-3 Level 2 cert #5389 (Hitachi Storage Hardware Encryption Module), validated July 9, 2026, active, hardware module. ECDSA signature verification is classical. No PQC algorithm listed. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5389)
- **VSP E/G/F series**: No PQC statement or release note found for these arrays. Checked the Hitachi security page and general searches only; support-portal release notes were not accessible without sign-in. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **VSP 5000 series**: No PQC statement or release note found for VSP 5000. Checked the Hitachi security page and general searches only; support-portal release notes were not accessible without sign-in. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **Virtual Storage Software Block**: No PQC mention found in public sources searched. Product documentation on docs.hitachivantara.com returned HTTP 401 for several documents; not accessed. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **VSP One File**: Searched for PQC, TLS and FIPS content for VSP One File; found no relevant public page.
- **VSP One Object**: Datasheet resolves but no PQC or quantum term found in its extracted text. A search summary of the v3.3 release notes (build 3.3.0.176) described security hardening only; those notes were not directly readable (HTTP 401), so min\_version is just the latest build seen, not a PQC feature. [Source, vendor docs](https://hitachivantara.com/content/dam/hvac/pdfs/datasheet/vsp-one-object.pdf)
- **Hitachi Content Platform (HCP) (HCP 10.0.1)**: HCP 10.0.1 release notes (RN-RC001-113, May 2026) say HCP can be set to a TLS 1.3 minimum (item HCP-43818, tied to HCP 9.4). TLS 1.3 is a prerequisite for hybrid PQC key exchange, but the notes mention no ML-KEM or hybrid groups and no FIPS mode detail. Other docs.hitachivantara.com documents returned HTTP 401. [Source, vendor docs](https://docs.hitachivantara.com/api/khub/documents/jql1LkAnY9Pd8pTUaTQybQ/content)
- **Hitachi Ops Center**: No PQC mention found. The Hitachi security advisories page lists no PQC item for Ops Center. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **Hitachi Data Protection / Data Cloud**: No PQC statement or product-level PQC information found in public searches.
- **Pentaho (enterprise)**: Not researched in depth; no PQC information surfaced in general searches.
