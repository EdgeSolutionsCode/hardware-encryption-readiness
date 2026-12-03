# Utimaco

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Key management.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/utimaco.csv](../data/vendors/utimaco.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

Checking a specific model or part number? See [Utimaco part numbers](utimaco-part-numbers.md).

## Available now

### u.trust General Purpose HSM Se-Series

- **Root of trust · ML-KEM, ML-DSA**. Models: Se100, Se2k, Se5k, Se15k, Se40k; u.trust Se-Series (current generation). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: firmware update.
  What to do: On an existing u.trust GP HSM Se-Series, ask Utimaco for the Quantum Protect firmware package and activate it in the field; test first with the free simulator, and check the exact firmware release and FIPS mode with Utimaco before using it where FIPS validation is required.
  **Claim check:** The Se-Series datasheet says all models are future-proof with post quantum cryptography readiness. Utimaco's Quantum Protect page describes PQC as a separate add-on package and ML-KEM as a key-encapsulation operation exposed to applications by the HSM. No hybrid mode is documented.
  Vendor's wording: ML-KEM (FIPS 203), ML-DSA (FIPS 204)
  Notes: Quantum Protect is an add-on application package (firmware module) activated in the field on an existing Se-Series HSM; applications reach it through PKCS #11 vendor-defined mechanisms. The Quantum Protect page names the Se-Series as the supported platform and gives no firmware version or minimum version. The ML-KEM and ML-DSA implementations hold NIST CAVP certificate A7400 (Lattice Module - ML 1.1.3.1, validated September 17, 2025, environment: containerized HSM). The HSM's FIPS 140-3 Level 3 module certificate (CMVP #5223, listed as u.trust Anchor) does not list ML-KEM or ML-DSA among its approved algorithms, so PQC operations are not shown as inside the FIPS-validated boundary. Utimaco pages do not state whether a hybrid classical plus PQC mode exists. No throughput figures are published on these pages.
  [Source, vendor docs](https://utimaco.com/products/firmware/quantum-protect) · [Announcement](https://utimaco.com/news/press-releases/utimaco-launches-quantum-protect-solution-and-free-pqc-simulator)
- **Root of trust · LMS, XMSS**. Models: Se100, Se2k, Se5k, Se15k, Se40k; u.trust Se-Series (current generation). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: firmware update.
  What to do: Use LMS or HSS for firmware or code signing on a Se-Series HSM after activating Quantum Protect; ask Utimaco whether XMSS is CAVP-validated if your policy requires it.
  Vendor's wording: LMS, HSS, XMSS, XMSS-MT
  Notes: Stateful hash-based signatures, part of the Quantum Protect add-on. Utimaco states a patented state-management method for these schemes (needed for backup and high-availability setups, per the April 22, 2026 blog). CAVP certificate A7401 (Stateful hash based Module (HBS) 1.4.2.0, validated September 17, 2025) lists LMS only (KeyGen, SigGen, SigVer, with SHA2-256); no CAVP entry for XMSS or XMSS-MT was found. The FIPS 140-3 module certificate #5223 lists no LMS or XMSS. Signature schemes only, so they do not provide key exchange. Stateful schemes require careful one-time-key state handling.
  [Source, vendor docs](https://utimaco.com/products/firmware/quantum-protect) · [Announcement](https://utimaco.com/news/press-releases/utimaco-launches-quantum-protect-solution-and-free-pqc-simulator)

### u.trust General Purpose HSM CSe-Series

- **Root of trust · ML-KEM, ML-DSA, LMS, XMSS**. Models: CSe100, CSe2k, CSe5k; u.trust CSe-Series (newest line, architected for FIPS 140-3 Level 4). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: firmware update.
  What to do: If you own a u.trust CSe-Series HSM, ask Utimaco to confirm the Quantum Protect firmware release for CSe hardware, then activate it in the field.
  **Claim check:** The Quantum Protect page names only the Se-Series as supported platform while the CSe-Series page and blog say CSe is upgradable; the public pages do not reconcile this.
  Vendor's wording: ML-KEM, ML-DSA, LMS, HSS, XMSS, XMSS-MT
  Notes: The CSe-Series page says the HSMs are in-field upgradable with PQC algorithms such as ML-KEM, ML-DSA, LMS, HSS, XMSS and XMSS-MT, and the April 22, 2026 blog says the Quantum Protect package activates on existing Se-Series and CSe-Series hardware. The Quantum Protect product page itself names only the Se-Series as supported platform (its menu lists Quantum Protect under CSe-Series too). No firmware version stated. The CSe-Series page says FIPS 140-3 Level 4 is in progress, not validated.
  [Source, vendor docs](https://utimaco.com/data-protection/gp-hsm/utrust-general-purpose-hsm-cse-series) · [Announcement](https://utimaco.com/news/blog-posts/post-quantum-hsm-migration-2029)

### Quantum Protect Simulator

- **Other · ML-KEM, ML-DSA, LMS, XMSS**. Models: Quantum Protect Simulator (free download); n/a (software). FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Test PQC integration against the free Quantum Protect simulator before ordering the firmware package for a production HSM.
  Vendor's wording: ML-KEM, ML-DSA, LMS, HSS, XMSS, XMSS-MT
  Notes: Free simulator for evaluation, development and integration testing without buying or installing hardware. The simulator page says it supports lattice-based and hash-based algorithms recommended by NIST and BSI. It runs in software and is not a substitute for a deployed HSM. Keyfactor EJBCA documentation says Quantum Protect works with both the simulator and physical u.trust HSMs.
  [Source, vendor docs](https://utimaco.com/data-protection/simulators-and-trials/quantum-protect-simulator) · [Announcement](https://utimaco.com/news/press-releases/utimaco-launches-quantum-protect-solution-and-free-pqc-simulator)

### Enterprise Secure Key Manager (ESKM)

- **Other**. Models: ESKM L1 (vESKM virtual), L2, L3, L4 (1U appliances); n/a. Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: Ask Utimaco which ESKM release stores which PQC key types over KMIP before relying on it for PQC keys.
  **Claim check:** Utimaco's ESKM page says ESKM can manage keys created with post quantum cryptography algorithms recommended by NIST and BSI. It names no algorithms, ESKM release or supported KMIP key types.
  Vendor's wording: PQC keys (algorithms not named)
  Notes: The ESKM page says that through crypto-agility it can manage keys created with post quantum cryptography algorithms recommended by NIST and BSI, and it conforms with KMIP 1.0 through 3.0. It names no algorithms, ESKM release, or KMIP PQC key types, and gives no minimum software version. The page lists FIPS 140-2 Level 1 to 4 by model with FIPS 140-3 Level 2 pending for the L2 appliance. Whether the HSM embedded in L3 and L4 can take Quantum Protect is not stated. Utimaco's PQC readiness page says ESKM governs the PQC key lifecycle.
  [Source, vendor docs](https://utimaco.com/node/256)

## Planned or in preview

### u.trust General Purpose HSM Se-Series

- **Root of trust · SLH-DSA**. Models: Se100, Se2k, Se5k, Se15k, Se40k; u.trust Se-Series (current generation). Announced (roadmap, no date given (Quantum Protect page; April 22, 2026 blog)). FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: firmware update.
  What to do: Do not plan on SLH-DSA in the Se-Series HSM today; ask Utimaco for a date, and use ML-DSA or LMS in the meantime.
  **Claim check:** A Utimaco blog dated October 7, 2025 lists SLH-DSA (SPHINCS+) among the algorithms its NIST validation covers, but the two linked CAVP certificates (A7400, A7401) list ML-KEM, ML-DSA and LMS only, and the product page says SLH-DSA is still in progress.
  Vendor's wording: SLH-DSA (FIPS 205)
  Notes: The Quantum Protect page marks SLH-DSA (FIPS 205) as in progress and the April 22, 2026 Utimaco blog says it is on the roadmap. No release date was found. FrodoKEM and Classic McEliece are not mentioned on any Utimaco page reviewed.
  [Source, vendor docs](https://utimaco.com/products/firmware/quantum-protect) · [Announcement](https://utimaco.com/news/blog-posts/post-quantum-hsm-migration-2029)

### u.trust Anchor

- **Root of trust**. Models: u.trust Anchor (containerized HSM platform; NIST lists it as one module); u.trust Anchor platform. Announced (March 5, 2024). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: firmware update.
  What to do: Treat u.trust Anchor as the platform name for the Se-Series and CSe-Series HSMs and follow their Quantum Protect rows; ask Utimaco to confirm which models CMVP #5223 covers.
  **Claim check:** The 2024 release calls the HSM Q-safe, but the FIPS 140-3 certificate for the same platform name lists no post-quantum algorithms and the release names none.
  Vendor's wording: PQC algorithms run in HSM (none named)
  Notes: A March 5, 2024 partner press release calls it the Q-safe u.trust Anchor General Purpose HSM and speaks of PQC or hybrid certificates executing inside the HSM, but names no algorithm. NIST CMVP certificate #5223 (FIPS 140-3 Level 3, validated April 1, 2026, active, sunset March 31, 2031) lists the module as u.trust Anchor and its approved-algorithm list has no ML-KEM, ML-DSA, LMS, SLH-DSA or XMSS entries. The NIST CAVP certificates for Utimaco's PQC code (A7400, A7401) show the operating environment as a containerized HSM. Utimaco's current pages sell the same hardware as the u.trust GP HSM Se-Series and CSe-Series; no current page maps the name Anchor to specific models.
  [Source, vendor announcement](https://utimaco.com/news/press-releases/utimaco-and-infosec-global-partner-facilitate-post-quantum-cryptography)

## Can't be upgraded

- **CryptoServer General Purpose HSM (older Se-Series, end of life) (Se12, Se52, Se500, Se1500 (PCIe card and LAN V5 appliance); CryptoServer Se-Series (previous generation, before u.trust))**: End of life; will not get Root of trust. Plan to replace these HSMs with u.trust GP HSM Se-Series before March 2027, which Utimaco names as the migration target and can add PQC through Quantum Protect. [Source, vendor docs](https://utimaco.com/cryptoserver-se-series-end-of-life-is-approaching)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **CryptoServer General Purpose HSM CSe-Series (CSe10, CSe100 (PCIe card and LAN appliance); CryptoServer CSe-Series (not the u.trust CSe-Series))**: The page lists only classical algorithms (RSA, ECDSA, EdDSA, DH/ECDH, AES) and states FIPS 140-3 Level 4 for physical security. The April 22, 2026 Utimaco blog names Quantum Protect only for the u.trust Se-Series and CSe-Series. No end-of-life notice for this line was found, and the CryptoServer CP5 name appears on Utimaco pages only in file names. Key exchange: not post-quantum ready. [Source, vendor docs](https://utimaco.com/data-protection/gp-hsm/cryptoserver-general-purpose-hsm-cse-series)
- **Atalla AT1000 Payment HSM (Atalla AT1000; n/a)**: The AT1000 page states FIPS 140-3 Level 3 and PCI PTS HSM v4 and makes no post-quantum statement; quantum appears only in site navigation. Utimaco's Quantum Protect package is listed for the u.trust GP HSM lines, not for payment HSMs. Key exchange: not post-quantum ready. [Source, vendor docs](https://utimaco.com/secure-payments/payment-hsm/atalla-at-1000-payment-HSM)
- **CryptoSec Payment HSM (CryptoSec Payment HSM; n/a)**: The page certifies PCI PTS HSM v3.0 and has no post-quantum statement in its body; quantum appears only in site navigation. Key exchange: not post-quantum ready. [Source, vendor docs](https://utimaco.com/secure-payments/payment-hsm/cryptosec-payment-hsm)
- **LAN Crypt File and Folder Encryption (LAN Crypt v14 (Classic on-prem, Cloud, 2Go); n/a (software))**: The page lists AES 128 and 256 bit (AES-256 and XTS-AES recommended), RSA up to 4096 bits for certificates, and no post-quantum algorithm; quantum appears only in site navigation. AES-256 is a symmetric cipher; the only public-key algorithm the page lists is RSA, which a quantum computer would break, and no PQC key protection is described. Key exchange: not post-quantum ready. [Source, vendor docs](https://utimaco.com/data-protection/data-encryption/lan-crypt-file-and-folder-encryption)
