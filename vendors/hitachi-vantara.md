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
  **Claim check:** The paper says the switch 'uses quantum-resistant algorithms' and lists ML-KEM, ML-DSA and LMS. It does not say which functions use ML-KEM for session key exchange. The algorithms are attributed to the Brocade switch.
  Vendor's wording: ML-DSA, ML-KEM, LMS (stated for the Brocade Gen 8 SAN switch, not for the Hitachi array)
  Notes: Hitachi-hosted TechTarget/ESG paper (Nov 2025) on a Hitachi plus Broadcom Brocade Gen 8 solution. The PQC algorithms are attributed to the Brocade switch (Broadcom product, signed firmware). The paper does not say the Hitachi array itself supports PQC. Vendor-sponsored claim; no version, default or FIPS detail. No performance figure or hardware/software statement is published for PQC.
  [Source, vendor docs](https://www.hitachivantara.com/content/dam/hvac/pdfs/analyst-content/building-quantum-safe-san-for-enterprise-ai-era.pdf) · [Announcement](https://www.hitachivantara.com/en-us/partners/technology-alliance-partner/brocade)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **VSP One Block (VSP One Block High End)**: Hitachi eBook (c) 2025 presents a 'quantum-safe security architecture' with Brocade Gen 8: 256-bit encryption, Root of Trust across storage and SAN, FIPS 140-3 Level 2. No PQC algorithm, version or date is given for the Hitachi array. No performance figure or hardware/software statement is published for PQC. Claim check: The Hitachi eBook calls the Hitachi plus Brocade design 'quantum-safe' and 'quantum-resistant', citing 256-bit encryption and Root of Trust. It names no PQC key-exchange algorithm for the Hitachi array. [Source, vendor docs](https://www.hitachivantara.com/content/dam/hvac/pdfs/ebook/brocade-gen-8-vsp-one-block-two-leaders-one-solution.pdf) · [Announcement](https://www.hitachivantara.com/en-us/partners/technology-alliance-partner/brocade)
- **VSP One Block (VSP One Block 20)**: FIPS 140-3 Level 1 cert #5086 (Hitachi Embedded Storage Manager Kernel Crypto API module), validated 10/23/2025, active. Lists no ML-KEM, ML-DSA, SLH-DSA, LMS or XMSS. No PQC found for the management software. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5086)
- **VSP One Block (VSP One Block 20)**: FIPS 140-3 Level 1 cert #5013 (Hitachi Storage Hybrid Firmware Encryption Module), validated 04/29/2025, active. Symmetric AES only; no PQC algorithm listed. Trust Center statement cites AES-256 for data at rest generally. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5013)
- **VSP One Block (VSP One Block 85)**: FIPS 140-3 Level 2 cert #5389 (Hitachi Storage Hardware Encryption Module), validated July 9, 2026, active, hardware module. ECDSA signature verification is classical. No PQC algorithm listed. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5389)
- **VSP E/G/F series**: The Hitachi security page links Hitachi Vantara's company-wide PQC statement (https://www.hitachivantara.com/content/dam/hvac/pdfs/legal/trust-center-pqc-statement.pdf), which names no product, version, date or PQC algorithm. It says Hitachi Vantara 'is monitoring developments in Post-Quantum Cryptography (PQC)' and that its approach 'includes evaluating relevant PQC algorithms and their potential use in key exchange and digital signature mechanisms within established protocols such as Transport Layer Security (TLS) and Internet Protocol Security (IPsec), where appropriate'. Release notes for these arrays are behind a support-portal sign-in, and this row does not cover them. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **VSP 5000 series**: The Hitachi security page links Hitachi Vantara's company-wide PQC statement (https://www.hitachivantara.com/content/dam/hvac/pdfs/legal/trust-center-pqc-statement.pdf), which names no product, version, date or PQC algorithm. It says Hitachi Vantara 'is monitoring developments in Post-Quantum Cryptography (PQC)' and that its approach 'includes evaluating relevant PQC algorithms and their potential use in key exchange and digital signature mechanisms within established protocols such as Transport Layer Security (TLS) and Internet Protocol Security (IPsec), where appropriate'. Release notes for VSP 5000 are behind a support-portal sign-in, and this row does not cover them. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **Virtual Storage Software Block**: The Hitachi security page links Hitachi Vantara's company-wide PQC statement (https://www.hitachivantara.com/content/dam/hvac/pdfs/legal/trust-center-pqc-statement.pdf), which names no product, version, date or PQC algorithm. It says Hitachi Vantara 'is monitoring developments in Post-Quantum Cryptography (PQC)' and that its approach 'includes evaluating relevant PQC algorithms and their potential use in key exchange and digital signature mechanisms within established protocols such as Transport Layer Security (TLS) and Internet Protocol Security (IPsec), where appropriate'. This row does not cover the Virtual Storage Software Block documentation on docs.hitachivantara.com. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **VSP One File**: No public Hitachi page on PQC, TLS or FIPS for VSP One File was found.
- **VSP One Object**: The datasheet has no PQC or quantum term. Build 3.3.0.176 (v3.3) is the latest build listed; it is not tied to a PQC feature. [Source, vendor docs](https://hitachivantara.com/content/dam/hvac/pdfs/datasheet/vsp-one-object.pdf)
- **Hitachi Content Platform (HCP) (HCP 10.0.1)**: HCP 10.0.1 release notes (RN-RC001-113, May 2026) say HCP can be set to a TLS 1.3 minimum (item HCP-43818, tied to HCP 9.4). TLS 1.3 is a prerequisite for hybrid PQC key exchange, but the notes mention no ML-KEM or hybrid groups and no FIPS mode detail. [Source, vendor docs](https://docs.hitachivantara.com/api/khub/documents/jql1LkAnY9Pd8pTUaTQybQ/content)
- **Hitachi Ops Center**: No PQC mention found. The Hitachi security advisories page lists no PQC item for Ops Center. [Source, vendor docs](https://hitachivantara.com/en-us/security)
- **Hitachi Data Protection / Data Cloud**: Hitachi Vantara's company-wide PQC statement (https://www.hitachivantara.com/content/dam/hvac/pdfs/legal/trust-center-pqc-statement.pdf) names no product. This row cites no Hitachi Data Protection or Data Cloud document, so it records no product-level PQC statement either way.
- **Pentaho (enterprise)**: No public Hitachi PQC information for Pentaho was found.
