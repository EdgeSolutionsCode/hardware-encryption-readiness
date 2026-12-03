# Futurex

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Key management.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/futurex.csv](../data/vendors/futurex.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Excrypt HSM platform

- **Root of trust · ML-KEM, ML-DSA**. Models: Excrypt HSM (1U appliance, PCIe card, cloud); Next-generation Excrypt HSM (generation not named publicly). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: firmware update.
  What to do: Ask Futurex for the firmware version that enables ML-KEM/ML-DSA on your Excrypt HSM, whether it is PCI/FIPS-validated in that build, and the date SLH-DSA (hash-based fallback) ships.
  **Claim check:** 'Only PCI-validated HSM with PQC' and 'compliant with FIPS 203/204' are unverified superlatives: FIPS 203/204 define algorithms, and no CAVP/CMVP certificate for them or PCI listing entry was found; 'satisfy FIPS 140-3 Level 3' on the product page cites no certificate. ML-KEM here is an HSM key-encapsulation primitive; protocol-level use (TLS/IPsec) depends on the application.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); classical RSA/ECC kept alongside
  Notes: Datasheet (PDF created Sep 25, 2026) lists 'PQC: ML-KEM, ML-DSA' and Dual-stack RSA + PQC keypairs. Futurex release: 'PQC functionality can be enabled through an upgrade for new and existing Futurex solutions'; 'no hardware refresh required'. Datasheet also claims FIPS 140-3 Level 3 and PCI PTS HSM v4 with no certificate number; no Futurex FIPS 140-3 module certificate found on NIST CMVP (see CMVP row). No published performance impact for PQC operations. Which older models can take the upgrade is not stated publicly. PQC-enabled firmware first GA August 2024 per a Futurex VP; version number not public.
  [Source, vendor docs](https://www.futurex.com/hubfs/Datasheets/Excrypt%20HSM%20Datasheet.pdf) · [Announcement](https://www.futurex.com/news/futurex-sets-pqc-ready-standard)

### CryptoHub

- **Management plane · ML-KEM, ML-DSA**. Models: CryptoHub (CryptoHub Central 2U appliance, virtual container, cloud). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Ask Futurex which CryptoHub release and HSM firmware you need for ML-KEM/ML-DSA and whether PQC is enabled per tenant or per virtual HSM.
  **Claim check:** 'The only PQC-ready all-in-one' and 'PQC Platform of the Year' are marketing/award claims; the CryptoHub datasheet cites FIPS 140-2, a standard CMVP no longer accepts new submissions for.
  Vendor's wording: ML-KEM (key exchange); ML-DSA (signatures)
  Notes: Nov 20, 2025 release: 'CryptoHub supports ML-KEM for key exchange and ML-DSA for digital signatures'. Software/firmware version not stated. CryptoHub datasheet (Feb 2025) says 'PQC-ready FIPS 140-2 Level 3 and PCI HSM certified technology' (140-2, not 140-3) and names no algorithms. The HSM firmware behind CryptoHub is not named.
  [Source, vendor announcement](https://www.futurex.com/news/2025-overall-encryption-solution-provider-of-the-year-cybersecurity-breakthrough)

## Planned or in preview

### Excrypt HSM platform

- **Root of trust · FN-DSA, SLH-DSA, Falcon**. Models: Excrypt HSM. Announced (June 11, 2025). Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in hardware. How to get it: firmware update.
  What to do: Ask Futurex in writing whether SLH-DSA is shipping on your Excrypt HSM firmware today and which version.
  **Claim check:** Futurex sources disagree on SLH-DSA: 'on the horizon' (June 2025), supported (Nov 2025 CryptoHub list, PCI blog), absent from the Sep 2026 Excrypt datasheet. Treat as not confirmed GA.
  Vendor's wording: SLH-DSA (FIPS 205); FN-DSA (Falcon)
  Notes: June 11, 2025 release says SLH-DSA is 'on the horizon' (Futurex's own expansion of the acronym is wrong). Futurex VP interview on PCI SSC blog (undated) says firmware supports FIPS 203/204/205 and Falcon is implemented. Excrypt datasheet (Sep 2026) lists only ML-KEM and ML-DSA. Not resolved publicly. This is the non-lattice (hash-based) fallback relevant to the December 2, 2026 lattice disclosure.
  [Source, vendor announcement](https://www.futurex.com/news/futurex-sets-pqc-ready-standard)

### CryptoHub

- **Management plane · SLH-DSA**. Models: CryptoHub. Announced (November 20, 2025). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: Ask Futurex for the CryptoHub release that actually ships SLH-DSA.
  **Claim check:** Release lists SLH-DSA as supported; other Futurex statements and the Excrypt datasheet do not confirm it.
  Vendor's wording: SLH-DSA (FIPS 205)
  Notes: Nov 20, 2025 feature list names SLH-DSA, while the same release's key-exchange/signature sentence names only ML-KEM and ML-DSA, and the June 2025 release says SLH-DSA is on the horizon. Recorded as announced, not GA.
  [Source, vendor announcement](https://www.futurex.com/news/2025-overall-encryption-solution-provider-of-the-year-cybersecurity-breakthrough)
- **Management plane · FN-DSA, Falcon**. Models: CryptoHub. Announced (June 9, 2026). FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: No action; Falcon is a further lattice scheme and is no alternative if lattice math is in doubt.
  Vendor's wording: FN-DSA (Falcon)
  Notes: Blog (last updated June 9, 2026): Falcon not yet supported, 'CryptoHub is being prepared to support it'. Conflicts with PCI SSC blog interview saying Falcon is implemented in firmware.
  [Source, vendor docs](https://www.futurex.com/blog/new-nist-pqc-standards-use-cases)

### KMES Series 3

- **Other**. Models: KMES Series 3 Quantum-Safe Hybrid Certificate Authority. Announced (February 20, 2020). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Do not treat as NIST-standard PQC; ask Futurex whether the hybrid CA option is still sold and uses ML-DSA.
  **Claim check:** 2020 'quantum-safe' wording rests on pre-standard algorithms; not evidence of FIPS 203/204 readiness.
  Vendor's wording: Unnamed quantum-safe algorithms (ISARA) signed alongside classical (RSA/ECC) in one X.509 certificate
  Notes: 2020 release: quantum-safe algorithms 'can be turned on as needed'; KMES brochure (2020) lists 'Simultaneously sign with classical and quantum-safe algorithms'. Predates FIPS 203/204/205; algorithms not named and not stated to be ML-DSA. No current availability or version confirmation; KMES page today has no PQC mention.
  [Source, vendor announcement](https://www.futurex.com/news/futurex-announces-post-quantum-hybrid-certificate-authority-solution)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Futurex HSM and key management (all lines) (all)**: LMS/XMSS not named on any opened Futurex page, datasheet or release. A Futurex blog (post-quantum-cryptography-pqc-security-guide) mentions XMSS only as a generic example. [Source, vendor docs](https://www.futurex.com/hubfs/Datasheets/Excrypt%20HSM%20Datasheet.pdf)
- **CryptoHub (CryptoHub PKCS#11 developer guide: Post quantum cryptography)**: docs.futurex.com redirects to a login page; not signed in per rules. Gate type (customer vs open registration) not determinable. A search-index summary of the page (not opened) said it lists ML-DSA-44/65/87 and ML-KEM-512/768/1024 on PKCS#11 v3.2; treat as unverified. All Futurex firmware release notes and KB are behind the same login. [Source, customer support portal](https://docs.futurex.com/login?redirect=%2FDrivers_and_libraries%2FCryptoHub_PKCS11_developer_guide%2FPost_quantum_cryptography.md)
- **VirtuCrypt (VirtuCrypt cloud HSM / key management)**: VirtuCrypt page makes no PQC claim. The Excrypt datasheet lists Cloud as a deployment model for Excrypt HSM, so PQC may follow the Excrypt firmware. Page states both 'FIPS 140-3 Level 3' and 'FIPS 140-2 Level 3 validated' for VirtuCrypt HSMs. Claim check: Page cites both FIPS 140-3 and FIPS 140-2 for the same service; no certificate number. [Source, vendor docs](https://www.futurex.com/virtucrypt)
- **Vectera series (Vectera Plus)**: Vectera Plus pages and brochure (PDF modified June 3, 2026) cite FIPS 140-2 Level 3 only and make no PQC claim. The June 2025 release says PQC can be enabled by upgrade 'for new and existing Futurex solutions' without listing models. No part number printed on the datasheet. Futurex also lists Vectera Plus as a VirtuCrypt-deployable HSM. Claim check: Vendor says PQC upgrade covers 'existing Futurex solutions' but no Vectera Plus statement was found to support it. [Source, vendor docs](<https://www.futurex.com/hubfs/Web%20Resources%20(PDFs)/Uploads_05-28-24/Vectera_Plus.pdf>)
- **Vectera series (Vectera Elite)**: No Vectera Elite model appears on Futurex's Vectera series page or in search; Vectera Plus is the only Vectera model found. The model name may be wrong; check the customer's quote. [Source, vendor docs](https://www.futurex.com/products/vectera-series)
- **Excrypt series (legacy) (Excrypt Plus; Excrypt SSP Enterprise v.2)**: Excrypt Plus page cites FIPS 140-2 Level 3 and PCI PTS HSM v3, no PQC claim, no EOL label. It names Excrypt SSP Enterprise v.2 only as a throughput upgrade (20,000 TPS). Datasheet PDF dated April 2020. No part numbers. Separate from the next-generation 'Excrypt HSM' platform. [Source, vendor docs](https://www.futurex.com/products/excrypt-series)
- **KMES Series 3 (KMES Series 3 (Key Management Enterprise Server, 2U))**: Current KMES Series 3 page: embedded HSM certified FIPS 140-2 Level 3 and PCI PTS HSM; no PQC claim, no part number, no EOL label. KMES is absent from the main product menu (CryptoHub, VirtuCrypt, Excrypt HSM), suggesting CryptoHub is the successor, but Futurex does not say so. [Source, vendor docs](https://futurex.com/products/kmes-series-3)
- **Guardian Series 3 (Guardian Series 3 (2U management appliance))**: Product page cites FIPS 140-2 Level 3 compliant; brochure (2020) the same; no PQC claim, no part number, no EOL label. [Source, vendor docs](https://www.futurex.com/crypto-management/guardian-series-3)
- **Futurex CMVP-listed modules (legacy) (GSP3000 Hardware Security Module; EXP1000 Hardware Security Module; GSP3000 / EXP1000 generation, FxOS 7.0.0.x; GSP3000: 9800-2079 Rev7 through Rev11D.A; EXP1000: 9850-0365 Rev10, 9800-2082 Rev 10 through Rev 11A (per CMVP))**: CMVP certs #4085 (GSP3000, FW 7.0.0.4) and #4086 (EXP1000, FW 7.0.0.3, https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4086) are FIPS 140-2, Level 3, status Historical ('moved to historical list due to sunsetting'). Older #3346, #3373, #1577, #764, #2917 also Historical. NIST search for vendor Futurex with Active status returned no certificates. Futurex does not map these module names to the marketed Vectera Plus/Excrypt names publicly. Key exchange: not post-quantum ready. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4085)
- **Futurex CMVP-listed modules (current) (GSP4000 Hardware Security Module (FxOS version 7, NXP Layerscape LX2162RE82029B); GSP4000; 9800-6521 (entropy source version))**: Only current-generation Futurex item found on CMVP: entropy certificate E324 (Futurex Cryptographic Module, 'GSP 4000 HSM'), validation dated 4/9/2026. No FIPS 140-3 module certificate for it found; a search-engine summary mentioned a GSP4000 FIPS 140-3 module on the in-process list (9/27/2024) but the in-process list as fetched showed no Futurex entry. Futurex does not publicly say GSP4000 is the Excrypt HSM. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/entropy-validations/certificate/324)
