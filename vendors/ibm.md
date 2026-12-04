# IBM

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Servers, Storage, Security tools. Scope: IBM Z and LinuxONE, Power, FlashSystem and Guardium Quantum Safe.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/ibm.csv](../data/vendors/ibm.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

Checking a specific model or part number? See [IBM part numbers](ibm-part-numbers.md).

## Available now

### IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11)

- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM, ML-DSA, HashML-DSA**. Models: IBM z17; IBM LinuxONE 5 with Crypto Express8S (IBM 4770 HSM); z17 / LinuxONE 5; FC 0908 (dual-HSM); FC 0909 (single-HSM). From CCA 8.4 on CEX8S; HCR77D2 or HCR77E0 (APAR OA66395 CCA; OA67885 EP11). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: software update.
  What to do: On z17 or LinuxONE 5 with Crypto Express8S, apply the ICSF APAR for your z/OS level and CCA 8.4 firmware, then have applications generate ML-DSA or ML-KEM keys through CCA or EP11.
  Vendor's wording: ML-DSA 4,4 / 6,5 / 8,7 and HashML-DSA (FIPS 204); ML-KEM 512 / 768 / 1024 (FIPS 203; 512 is EP11 only); hybrid ECDH + ML-KEM key agreement
  Notes: Applications call the new CCA key types (ML-DSA X'05'/X'07', ML-KEM X'06'); nothing is automatic. SG24-8525 is marked 'a draft IBM Redbook' on its abstract page; its Table 4-2 footnote says to check with an IBM representative for hardware driver levels. No performance figures found. LinuxONE 5 support is shown by IBM's Linux on Z page (https://www.ibm.com/docs/en/linuxonibm/lxsw/lxsw\_quantum.html: 'On LinuxONE 5, the Crypto Express 8S adapter is engineered to enable your post quantum journey') and the IBM roadmap. Applies to z/OS 2.5 or 3.1 ICSF.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://community.ibm.com/community/user/blogs/richard-kisley1/2025/06/26/cca-84-for-ibm-z17-z16-ml-kem-ml-dsa)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA, Kyber, Dilithium**. Models: IBM z16 with Crypto Express8S (IBM 4770 HSM); z16; FC 0908 (dual-HSM); FC 0909 (single-HSM). From CCA 8.4 on CEX8S; HCR77D2 or HCR77E0 (APAR OA66395 CCA; OA67885 EP11). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: firmware update.
  What to do: On z16 with Crypto Express8S, install the ICSF APAR and CCA 8.4 firmware (confirm the driver level with IBM), then move any CRYSTALS-Dilithium or Kyber test keys to ML-DSA and ML-KEM.
  Vendor's wording: ML-DSA 4,4 / 6,5 / 8,7; ML-KEM 512 / 768 / 1024 (512 EP11 only); pre-standard CRYSTALS-Dilithium R2/R3 and CRYSTALS-Kyber R2 also kept
  Notes: IBM's June 2025 CCA 8.4 post says it 'will also be made available on IBM z16'; the December 2025 draft Redbook lists z16 as supported. CRYSTALS names are not interoperable with the final ML-DSA and ML-KEM (Redbook 4.1.4). Hardware driver level that carries CCA 8.4 is not stated publicly; ask IBM. Toleration APAR OA66396 covers HCR77C0 and later.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://community.ibm.com/community/user/blogs/richard-kisley1/2025/06/26/cca-84-for-ibm-z17-z16-ml-kem-ml-dsa)
- **Other · Kyber, Dilithium**. Models: IBM LinuxONE Emperor 4 (LinuxONE 4, GA 1.5) with Crypto Express8S; LinuxONE 4 (z16 generation). From openCryptoki 3.20 with EP11 host 4.0; CCA library 8.0. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: not stated.
  What to do: Treat Emperor 4 Dilithium and Kyber support as pre-standard; plan the move to ML-KEM and ML-DSA only after IBM confirms CCA 8.4 for LinuxONE 4.
  Vendor's wording: CRYSTALS-Dilithium (third-round submission); CRYSTALS-Kyber (second-round submission, pre-standard)
  Notes: September 2024 Redbook covers CEX8S on z16 and LinuxONE 4 (GA 1.5) and says CEX7S 'already supports a base set of quantum algorithms', meaning the second-round versions. These are the pre-standard names, not ML-KEM or ML-DSA. The CCA library 8.0 route covers the pre-standard algorithms.
  [Source, vendor docs](https://redbooks.ibm.com/redbooks/pdfs/sg248547.pdf)

### IBM Z / LinuxONE: Linux on IBM Z software

- **TLS**. Models: Linux on IBM Z / LinuxONE 5 with Crypto Express8S (OpenSSL 3.5, openCryptoki); z17 / LinuxONE 5 (IBM names LinuxONE 5 only). From OpenSSL 3.5. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Run a distribution that ships OpenSSL 3.5 on Linux on IBM Z and check IBM's Linux on Z PQC page for the exact hardware support before enabling.
  Vendor's wording: NIST PQC via OpenSSL 3.5 (IBM page does not list algorithms); Crypto Express 7S and 8S adapters 'in CCA or EP11 mode'
  Notes: IBM roadmap: 'ICSF and OpenSSL 3.5 on Linux on IBM Z and IBM LinuxONE, with technology preview support on the IBM AIX operating system.' Algorithm list, defaults and FIPS-mode behavior of the Linux stack not found in IBM pages.
  [Source, vendor announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://www.ibm.com/docs/en/linuxonibm/lxsw/lxsw_quantum.html)

### IBM Z / LinuxONE: firmware

- **Secure boot · ML-DSA**. Models: IBM z17; IBM LinuxONE 5; z17 / LinuxONE 5. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in hardware. How to get it: none announced.
  What to do: Nothing to enable on z17 or LinuxONE 5; ask IBM which quantum-safe algorithm signs boot firmware if your policy names one.
  **Claim check:** IBM's z17 Technical Introduction (July 2026) describes a "dual-signature scheme, consisting of a combination of both classical and quantum-safe algorithms that are selected by NIST" and IBM's roadmap says "IBM z17 and IBM LinuxONE 5 deliver PQC-protected secure boot with dual-signed firmware". No IBM page reviewed names the algorithm or version for z17 boot firmware.
  Vendor's wording: Dual signature: classical plus NIST quantum-safe (IBM does not name the boot-signature algorithm for z17; ML-DSA named for Coupling Facility code)
  Notes: z17 Technical Introduction (July 2026): 'dual-signature scheme, consisting of a combination of both classical and quantum-safe algorithms that are selected by NIST ... anchored in the IBM Z Root of Trust'. IBM roadmap: 'IBM z17 and IBM LinuxONE 5 deliver PQC-protected secure boot with dual-signed firmware'. No LMS, XMSS or ML-DSA wording found for boot firmware itself.
  [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248580.pdf) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)
- **Secure boot · Dilithium**. Models: IBM z16; z16. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in hardware. How to get it: none announced.
  What to do: Nothing to enable on z16; z15 and earlier do not have this feature.
  Vendor's wording: Dual signature: quantum-safe plus classical (algorithm not named; Dilithium named for Crypto Express HSM firmware)
  Notes: SG24-8525 section 1.6.1: 'IBM z16 and later secure boot technology uses quantum-safe and classical digital signatures to perform a hardware-protected verification of the Initial Machine Load (IML) firmware.' Crypto Express HSM firmware uses a dual-signature scheme too. Redbook says z16 and later; LinuxONE 4 not named.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf)
- **Firmware signing · ML-DSA**. Models: IBM z17 Coupling Facility (CFCC); z17. On by default. FIPS behavior not stated. Hybrid not stated. How to get it: firmware update.
  What to do: Nothing to enable; update CFCC through normal IBM service.
  Vendor's wording: ML-DSA (FIPS 204)
  Notes: z17 Technical Introduction 4.5.2: 'CFCC boot and update processes are protected with ... (ML-DSA), which are standardized by NIST, for quantum-safe digital signatures.' Hybrid with a classical signature not stated for CFCC.
  [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248580.pdf)

### IBM Z / LinuxONE: management

- **Management plane**. Models: Trusted Key Entry (TKE) workstation with Crypto Express8S; z17 / z16. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Ask IBM which TKE code level carries the quantum-safe changes before relying on it for HSM administration.
  Vendor's wording: Quantum-safe authentication of CEX8S coprocessors and in-flight protection of CCA key parts (algorithm not named in this passage)
  Notes: SG24-8525 1.6.1: 'Changes were made to the TKE feature to use quantum-safe cryptography when authenticating Crypto Express8S (CEX8S) coprocessors, verifying replies ... and protecting key parts in flight for CCA.' TKE code level and algorithm not stated in the passage.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf)

### IBM Z / LinuxONE: z/OS data protection

- **Data at rest · Kyber, Dilithium**. Models: IBM z16 and later with Crypto Express8S and CPACF (pervasive encryption protected keys); z16, z17. From z16 and later firmware. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in hardware. How to get it: none announced.
  What to do: Use CEX8S-backed secure keys with CPACF protected keys on z16 or later; this covers key transport inside the machine only, not data in transit. Its Kyber key exchange is a pre-standard draft, not ML-KEM, and does not interoperate with ML-KEM peers.
  **Claim check:** The IBM Redbook (section 4.1.2) says "a hybrid key exchange mechanism that includes CRYSTALS-Kyber, CRYSTALS-Dilithium, and ECDH is used to securely negotiate a shared transport key (AES 256-bit key) between the Crypto Express8S HSM and the CPACF." IBM Z material calls pervasive encryption "quantum-safe encryption"; the data cipher is AES-256, a symmetric algorithm.
  Vendor's wording: AES-256 data keys; hybrid CRYSTALS-Kyber + CRYSTALS-Dilithium + ECDH key exchange between the CEX8S HSM and CPACF for the transport key
  Notes: Redbook 4.1.2: 'In IBM z16 and later firmware, a hybrid key exchange mechanism that includes CRYSTALS-Kyber, CRYSTALS-Dilithium, and ECDH is used to securely negotiate a shared transport key (AES 256-bit key) between the Crypto Express8S HSM and the CPACF.' This protects key hand-off inside the machine, not network sessions. Pre-standard algorithm names.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf)
- **Other**. Models: z/OS 3.2 RACF. From z/OS 3.2. Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Ask IBM for the RACF PQC envelope documentation if you plan to move to z/OS 3.2.
  Vendor's wording: PQC password envelopes (algorithm not named); Redbook also lists quantum-safe encrypted VSAM RACF database
  Notes: Roadmap line: 'z/OS 3.2 introduces RACF PQC password envelopes.'
  [Source, vendor announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients)

### IBM Power: firmware

- **Secure boot · ML-DSA**. Models: IBM Power11: E1180, S1122, S1124, L1122, L1124; Power11; 9080-HEU (E1180); 9824-22A (S1122); 9824-42A (S1124); 9856-22H (L1122); 9856-42H (L1124). From FW1110.00. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in hardware. How to get it: firmware update.
  What to do: Nothing to enable on Power11; keep firmware at FW1110.00 or later.
  **Claim check:** Two sections of SG24-8595 describe the signing differently: 4.7.1 says ML-DSA plus ECDSA, section 2.3.2 of the same Redbook says only 'Crystals-Dilithium and SHA3-512 ... replace the RSA and SHA2 methods'; the dual-signature statement in 4.7.1 is the more specific.
  Vendor's wording: Hybrid: firmware hash signed with both ML-DSA and ECDSA; ML-DSA and SHA3-512 replace RSA and SHA2 in the boot ROM check
  Notes: Redbook SG24-8595 4.7.1: 'the firmware hash is signed by two algorithms: ML-DSA ... and ECDSA' and 'The system proceeds only if both ML-DSA and ECDSA validations succeed'; public keys are embedded in the Power11 processor. Release notes: 'Support was added for Quantum Safe Secure Boot and LPM.' LMS and XMSS are not named in these sources. Other Power11 models (E1150, S1112) not individually confirmed. This is the first Power11 firmware: OK1110\_066 for E1180 and OB1110\_082 for the S and L models.
  [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248595.pdf) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://www.ibm.com/support/pages/ob1110082-fw111000-release-notes)
- **Secure boot**. Models: IBM Power E1050 (Power10 system) running in IBM PowerVS only; Power10; 9043-MRX. From FW1110.00 (MY1110\_082). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: firmware update.
  What to do: Do not assume customer-owned Power10 gets quantum-safe boot from this note; ask IBM.
  **Claim check:** Release-note wording appears copied across FW1110 packages; it does not clearly state that Power10 hardware verifies ML-DSA.
  Vendor's wording: 'Quantum Safe Secure Boot and LPM' (algorithm not named in the release note)
  Notes: Release note says the package is 'intended for IBM Power10 Systems running in PowerVS and can not be installed outside of PowerVS' and lists 'Support was added for Quantum Safe Secure Boot and LPM', but the same bullet appears in every FW1110 package and the page calls it the first Power11 firmware release. Treat as unconfirmed for customer-owned Power10.
  [Source, vendor docs](https://www.ibm.com/support/pages/my1110082-fw111000-release-notes)

### IBM Power: PowerVM

- **Other · hybrid-ML-KEM**. Models: IBM Power11 Live Partition Mobility (PowerVM); Power11. From FW1110.00 (first firmware listing Quantum Safe LPM). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: firmware update.
  What to do: Run LPM between Power11 servers at FW1110.00 or later to get ML-KEM protected migrations; Power10 and Power9 migrations stay classical.
  Vendor's wording: Hybrid ECC + ML-KEM key exchange; AES-GCM-256 data encryption
  Notes: IBM blog: 'LPM between two Power11 servers will use a hybrid key exchange protocol that makes use of both ECC and ML-KEM'; each system makes an ML-KEM key pair at boot, private half held in hypervisor secure memory. Applies only when both source and target are Power11. Whether it is on by default is not stated.
  [Source, vendor docs](https://community.ibm.com/community/user/blogs/daniel-frink/2025/09/09/powervm-post-quantum-security-for-lpm) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients) · [KB or guide](https://www.ibm.com/support/pages/ob1110082-fw111000-release-notes)

### IBM Power: HSM

- **Other**. Models: IBM 4770 PCIe Cryptographic Coprocessor for Power; Power11 (IBM names it for Power11). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: firmware update.
  What to do: If you use the IBM 4770 HSM on Power, ask IBM for the firmware level and supported ML-KEM and ML-DSA parameter sets.
  **Claim check:** Neither IBM source lists which PQC algorithms or firmware level the 4770 supports on Power.
  Vendor's wording: 'Traditional and quantum-safe algorithms' (NIST PQC; parameter sets not listed)
  Notes: Roadmap: 'Support for these standardized algorithms is also available in the IBM 4770 HSM for IBM Power.' SG24-8595: card is 'compliant with FIPS 140-2 Level 4 standards and supports both traditional and quantum-safe algorithms'. FIPS status of the PQC functions not stated.
  [Source, vendor docs](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b) · [KB or guide](https://www.redbooks.ibm.com/redbooks/pdfs/sg248595.pdf)

### IBM FlashSystem

- **Data at rest · ML-KEM, ML-DSA**. Models: IBM FlashSystem 5600; IBM FlashSystem 7600; IBM FlashSystem 9600 (with FlashCore Module 5, FCM5, EDSFF E3.L); FlashCore Module 5 (FCM5) drives; FlashSystem 5600, 7600 and 9600, announced February 10, 2026. From 9.1.2. Default not stated. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Run Storage Virtualize 9.1.2 or later with the FlashCore Module 5 drives these models ship with; the ML-KEM is inside the FCM5 drives, and IBM names no option to turn on.
  **Claim check:** IBM's roadmap says AES-256 'data at rest' protection is quantum-safe; true for the cipher, but the new PQC applies only to key hand-off and firmware authentication inside FCM5, not to host data in flight.
  Vendor's wording: ML-KEM (FIPS 203) and ML-DSA (FIPS 204); data encryption stays XTS-AES-256
  Notes: Redpaper: 'FCM5 further extends these capabilities through support for modern post-quantum cryptography standards, including ML-KEM and ML-DSA'; Table 4 shows PQC support 'Partial' (FCM4) vs 'Expanded' (FCM5). 'FCM4 and FCM5 are progressing through the FIPS 140-3 certification process.' Platform GA March 6, 2026 per IBM press release. What the algorithms protect (unlock PIN transport, firmware authenticity) comes from StorageReview, see third-party row. Does not protect host data in flight. This is the platform launch version. IBM states no PQC-specific minimum.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpapers/pdfs/redp5725.pdf) · [Announcement](https://newsroom.ibm.com/next-generation-ibm-flashsystem-portfolio)
- **Firmware signing · hybrid-ML-KEM, ML-DSA**. Models: IBM FlashSystem 5600; IBM FlashSystem 7600; IBM FlashSystem 9600 (FCM5): what the PQC protects, timing; FCM5. From 9.1.2. Default not stated. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: firmware update.
  What to do: Confirm with IBM that your FlashSystem 5600, 7600 or 9600 is on firmware 9.1.2 or later with FCM5 and which release enables the post-quantum features.
  Vendor's wording: Hybrid ML-DSA signatures verify module firmware; hybrid ML-KEM transports the unlock PIN to the module
  Notes: StorageReview (October 29, 2026) quoting IBM: 'available starting in October 2026 on eligible configurations running firmware 9.1.2 or later'. The IBM Redpaper and press release do not give this detail or date. The version comes from StorageReview.
  [Source, third party](https://www.storagereview.com/news/ibm-flashsystem-data-exfiltration-detection-post-quantum-cryptography) · [Announcement](https://newsroom.ibm.com/next-generation-ibm-flashsystem-portfolio)
- **Data at rest · Kyber, Dilithium**. Models: FlashSystem models using FlashCore Module 4 (U.2); FCM4. Default not stated. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in hardware. How to get it: new hardware needed.
  What to do: FCM4 drives carry the pre-standard hybrid scheme only; plan FCM5 hardware (FlashSystem 5600, 7600, 9600) for ML-KEM and ML-DSA.
  Vendor's wording: Hybrid RSA + pre-standard CRYSTALS-Kyber for secure key passing; CRYSTALS-Dilithium for authentication and firmware verification
  Notes: Redpaper: FCM4 'introduced hybrid IBM Quantum Safe cryptographic mechanisms that combine traditional RSA-based methods with precursor implementations of CRYSTALS-Kyber ... and CRYSTALS-Dilithium'. Pre-standard, not ML-KEM or ML-DSA. FCM4 and FCM5 FIPS 140-3 'progressing'; FCM3 is validated at Level 2.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpapers/pdfs/redp5725.pdf)

### IBM Cloud

- **TLS**. Models: IBM Cloud Internet Services (CIS). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. Runs in software. How to get it: turn on a setting.
  What to do: Use a PQC-capable browser or client to CIS; ask IBM which groups are offered to your origin servers.
  Vendor's wording: Post-quantum hybrid key agreement (algorithms not named)
  Notes: Roadmap table: CIS 'Supports post-quantum hybrid key agreement to secure connections between the PQC-supported client to CIS edge, and CIS edge to customer origin servers.' No docs page found naming groups (for example X25519MLKEM768) or how to enable.
  [Source, vendor announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients)

### IBM MQ

- **TLS · hybrid-ML-KEM**. Models: IBM MQ 10.0 on Windows, AIX, Linux (queue managers and C client). From IBM MQ 10.0.0.0; TLS 1.3 CipherSpec required. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Move channels to TLS 1.3 CipherSpecs on MQ 10.0, then set the SSLQS channel attribute to HYBMLKEM (or MLKEM) on both ends.
  Vendor's wording: ML-KEM (FIPS 203) alone (MLKEM) or hybrid (HYBMLKEM) via new SSLQS channel attribute
  Notes: IBM Community blog: 'From version 10.0.0.0 IBM MQ supports FIPS 203 ML-KEM ... in TLS channels on Windows, AIX and Linux platforms'; peers need an ECDSA or RSA (2048-bit) certificate. Hybrid takes more time per handshake (IBM says it is likely the less performant).
  [Source, vendor announcement](https://community.ibm.com/community/user/blogs/robert-parker1/2026/06/22/ibm-mq-quantum-safe-tls)

### IBM Db2

- **TLS · hybrid-ML-KEM**. Models: IBM Db2 12.1.5 (distributed / LUW). From Db2 12.1.5 (GSKit 9). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade distributed Db2 to 12.1.5, require TLS 1.3, and ask IBM for the GSKit setting that enables ML-KEM.
  **Claim check:** Article says Db2 is 'alignment with FIPS 140-3' next to the PQC list; no IBM page says the ML-KEM code path is FIPS 140-3 validated.
  Vendor's wording: ML-KEM key exchange, hybrid classical plus post-quantum, in TLS 1.3
  Notes: IBM article (June 5, 2026): 'With Db2 12.1.5, IBM is embedding quantum-safe capabilities ... GSKit 9 ... Support for quantum-resistant algorithms such as ML-KEM (Kyber) ... Hybrid cryptography ... Integration with TLS 1.3'. Roadmap: 'IBM MQ 10.0 and IBM Db2 12.1.5 support ML-KEM in TLS 1.3, in pure or hybrid mode for distributed environments.' Setting name and default not found; Db2 for z/OS not covered.
  [Source, vendor announcement](https://www.ibm.com/think/perspectives/how-ibm-db2-quantum-safe-approach-protects-enterprise-data) · [KB or guide](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)

### IBM Java

- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: IBM SDK, Java Technology Edition 8 (including Java SDK on z/OS). From 8.0.8.55 (SR8 FP55). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update IBM Java 8 to 8.0.8.55 or later; the hybrid group is offered by default but at the lowest preference, so set the supported-groups order to prefer it.
  Vendor's wording: Hybrid X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 for TLS 1.3
  Notes: APAR IJ55706: 'X25519MLKEM768 will be added by default on the bottom of the list of supported groups'; fixed in JDK 8 SR8 FP55 (ibmjsseprovider2.jar). Page lists Semeru Runtimes 11 and later only as a download link, so Semeru fix levels are not confirmed here. Roadmap: 'IBM Java 8 provides PQC key exchange, and IBM Semeru Runtime binaries add hardware-accelerated cryptography on IBM Z.'
  [Source, vendor docs](https://www.ibm.com/support/pages/apar/IJ55706) · [Announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)

## Planned or in preview

### IBM Z / LinuxONE: z/OS network security

- **TLS**. Models: z/OS Communications Server (AT-TLS, IPsec) and z/OS OpenSSH; z/OS on z16, z17. Announced (targeted 2027 (Wave 1); 'a communications server' 2027-2028). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Move z/OS applications to AT-TLS policy now and TLS 1.3, then wait for IBM's 2027 z/OS release; ask IBM for the exact release and APAR.
  Vendor's wording: PQC key exchange for TLS, IPsec, SSH (algorithms not named)
  Notes: IBM roadmap Wave 1: 'Delivering in 2027 ... TLS, IPsec, SSH and related communications capabilities to support PQC-based key exchange'; under trust and identity: 'further PQC enhancements for z/OS capabilities, such as RACF and a communications server' 2027-2028. IBM says AT-TLS makes algorithm change a policy change instead of an application change. IBM also says directional statements may change. IBM's pages name no ML-KEM TLS group for z/OS.
  [Source, vendor announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b) · [Announcement](https://newsroom.ibm.com/blog-ibm-advances-post-quantum-protections-for-clients)

### IBM FlashSystem

- **Other**. Models: FlashSystem Secure Fibre Channel HBAs (future). Announced (no date given (StorageReview, October 29, 2026)). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Do not count on quantum-safe Fibre Channel encryption yet; ask IBM for a date.
  Vendor's wording: Quantum-safe session-level encryption on the Fibre Channel fabric (algorithm not named)
  Notes: StorageReview: 'IBM has not given a date for the HBA piece, and the session-level encryption is described as a future capability.' No IBM page was found that mentions it.
  [Source, third party](https://www.storagereview.com/news/ibm-flashsystem-data-exfiltration-detection-post-quantum-cryptography)

### IBM Quantum Safe / Guardium Cryptography Manager

- **TLS**. Models: IBM Quantum Safe Proxy. Announced (October 27, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Ask IBM for availability and the supported TLS groups before planning around the Proxy.
  Vendor's wording: Not stated
  Notes: IBM: 'Quantum Safe Proxy: Seamlessly handle both legacy and post-quantum ready clients and servers by mitigating quantum computing risk and enabling compatibility and smooth interoperability.' No algorithms, version, or availability date found.
  [Source, vendor announcement](https://www.ibm.com/new/announcements/what-s-new-ibm-quantum-safe-enables-confident-post-quantum-cryptography-migration)

### IBM MQ

- **TLS**. Models: IBM MQ on z/OS, IBM i and other clients (Java, .NET, JMS) and non-TLS components. Announced (future releases, no date (IBM MQ blog, June 22, 2026)). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. Runs in software. How to get it: software update.
  What to do: MQ on z/OS, IBM i and non-C clients do not have ML-KEM TLS yet; keep classical TLS 1.3 and ask IBM for the statement of direction.
  Notes: Blog: 'this functionality is only available for TLS channels on AIX, Linux and Windows platforms and within C client libraries and queue managers. Other platforms, client libraries and components ... will continue to roll out Quantum Safe support ... in future releases.' The blog's statement-of-direction link was missing when a reader asked (comment, June 23, 2026).
  [Source, vendor announcement](https://community.ibm.com/community/user/blogs/robert-parker1/2026/06/22/ibm-mq-quantum-safe-tls)

## Can't be upgraded

- **IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11) (Crypto Express7S (carry-forward on z17; z16, z15); IBM 4769 HSM; FC 0898 (dual-HSM); FC 0899 (single-HSM))**: Not supported, per the vendor's own statement. Newer hardware is needed. Replace Crypto Express7S with Crypto Express8S (FC 0908 or FC 0909) on z17 or z16 to get ML-KEM and ML-DSA. [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf) · [KB or guide](https://www.redbooks.ibm.com/redbooks/pdfs/sg248580.pdf)
- **IBM Power: firmware (IBM Power9; Power9)**: Not supported, per the vendor's own statement. Newer hardware is needed. Power9 has no quantum-safe secure boot; plan replacement with Power11. [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248595.pdf)
- **IBM FlashSystem (FlashSystem models using FlashCore Module 4 (U.2); FCM4)**: Data at rest needs this hardware; installed older hardware will not get it. FCM4 drives carry the pre-standard hybrid scheme only; plan FCM5 hardware (FlashSystem 5600, 7600, 9600) for ML-KEM and ML-DSA. [Source, vendor docs](https://www.redbooks.ibm.com/redpapers/pdfs/redp5725.pdf)
- **IBM FlashSystem (IBM FlashSystem 5015; IBM FlashSystem 5035 (FS5035-3N2, FS5035-3N4 and FS5035-X); IBM FlashSystem 5045; IBM FlashSystem 5200; IBM FlashSystem 5300; IBM FlashSystem 7200; IBM FlashSystem 7300; IBM FlashSystem 9100; IBM FlashSystem 9200; IBM FlashSystem 9500; IBM FlashSystem 9500R and variants (models other than 5600, 7600 and 9600: FCM5 media and its ML-KEM and ML-DSA); U.2 FlashCore Module generations (FCM1 to FCM4))**: Not supported, per the vendor's own statement. Newer hardware is needed. Older FlashSystem arrays cannot take FCM5 modules, so they cannot get FCM5 ML-KEM and ML-DSA; FCM4 drives have pre-standard Kyber and Dilithium. FlashSystem 5600, 7600 and 9600 take FCM5. [Source, vendor docs](https://www.redbooks.ibm.com/redpapers/pdfs/redp5725.pdf) · [Announcement](https://newsroom.ibm.com/next-generation-ibm-flashsystem-portfolio)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### IBM Z / LinuxONE: crypto discovery

- **Crypto inventory**. Models: IBM Z Crypto Discovery and Inventory (zCDI); z/OS on z16, z17. From zCDI 1.1.0. How to get it: software update.
  What to do: Deploy zCDI to inventory which z/OS applications still use RSA, ECC or weak algorithms before planning PQC migration.
  Vendor's wording: n/a
  Notes: Redbook 5.6: browser-based dashboard that inventories keys, algorithms and cryptographic usage across z/OS; works with z/OS Encryption Readiness Technology (zERT) and IBM Crypto Analytics Tool. The product runs in z/OS Container Extensions.
  [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf) · [Announcement](https://www.ibm.com/products/z/quantum-safe)

### IBM Power: crypto discovery

- **Crypto inventory**. Models: IBM PowerSC 2.3 (AIX, IBM i, Linux endpoints); Power. From PowerSC 2.3. How to get it: software update.
  What to do: Enable Quantum Safe Analysis scans in PowerSC 2.3 to inventory crypto on AIX, IBM i and Linux partitions.
  Vendor's wording: n/a
  Notes: Redbook 4.7.3: 'Quantum Safe Analysis' scans for ciphers, keys and certificates on a schedule and reports algorithms that might be vulnerable to quantum attacks.
  [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248595.pdf) · [Announcement](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)

### IBM Quantum Safe / Guardium Cryptography Manager

- **Crypto inventory**. Models: IBM Quantum Safe Cryptography Manager (Guardium Cryptography Manager 1.0.0 docs). From Helm install on Kubernetes or Red Hat OpenShift. How to get it: software update.
  What to do: Use Cryptography Manager to inventory certificates, keys and algorithms across your estate and rank PQC violations.
  Vendor's wording: n/a (reports classical and post-quantum violations)
  Notes: Docs: 'continuously monitors assets, evaluates them against system-defined and custom rule-based policies'; ingests CBOM for code assets and Quantum Safe Explorer findings; policies aligned to NIST. IBM's October 27, 2026 announcement names the suite IBM Quantum Safe; the roadmap says a readiness registry arrives in 4Q 2026.
  [Source, vendor docs](https://www.ibm.com/docs/en/guardium-cm/1.0.0?topic=overview) · [Announcement](https://www.ibm.com/new/announcements/what-s-new-ibm-quantum-safe-enables-confident-post-quantum-cryptography-migration)
- **Crypto inventory**. Models: IBM Quantum Safe Explorer. How to get it: software update.
  What to do: Scan in-house source repositories with Quantum Safe Explorer to produce a CBOM before choosing replacement algorithms.
  Vendor's wording: n/a
  Notes: IBM: 'Discover cryptographic artifacts, vulnerabilities and crypto-agility anti-patterns in source code. Use insights to remediate and generate CBOMs.' Roadmap lists it under discovery tools 'available today'.
  [Source, vendor announcement](https://www.ibm.com/new/announcements/what-s-new-ibm-quantum-safe-enables-confident-post-quantum-cryptography-migration) · [KB or guide](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11) (IBM LinuxONE Emperor 4 (LinuxONE 4) with Crypto Express8S: NIST ML-KEM and ML-DSA; LinuxONE 4 (z16 generation))**: IBM's Linux on Z PQC page names only LinuxONE 5 and says 'Starting with Crypto Express 7S, adapters in CCA or EP11 mode provide first versions of post quantum cryptographic' algorithms. The z16 CCA 8.4 post covers z16 but never says LinuxONE 4. Likely the same firmware as z16; not confirmed in any IBM page. [Source, vendor docs](https://www.ibm.com/docs/en/linuxonibm/lxsw/lxsw_quantum.html)
- **IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11) (IBM z15; z15)**: Inferred from absence: IBM z15 is missing from the ML-KEM and ML-DSA entries in IBM's Redbook table, which lists only z17 and z16; the vendor does not say it is unsupported. Redbook Table 4-2 lists ML-DSA and ML-KEM for z17 and z16 only; z15 appears only for CRYSTALS-Dilithium 6,5 (second-round submission) on Crypto Express7S (APARs OA58880 CCA, OA58358 EP11). Section 1.6.1 says quantum-safe secure boot is 'z16 and later'. This comes from IBM's tables, not from an IBM end-of-support notice. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf)
- **IBM Z / LinuxONE (IBM z14 and earlier; z14 and earlier)**: Inferred from absence: z14 and earlier are not covered by IBM's Redbook, which applies to z17, z16 and z15 only; the vendor does not say it is unsupported. IBM's Redbook states it applies to z17, z16 and z15 only. No IBM page describes PQC on z14 or earlier. [Source, vendor docs](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf)
- **IBM Power: firmware (IBM Power10 (customer-owned, FW1050 and FW1060 families); Power10)**: FW1060.00 release notes (ML1060\_053) mention no quantum-safe feature. SG24-8595 Table 2-1 shows Power10 'Hardware-rooted ECDSA and SHA3' for secure boot; section 4.7.1 says Power11 'builds on the foundation that was laid by IBM Power10' but gives no Power10 PQC feature. The same table's 'Quantum-safe readiness' row says Power10 'Enhanced support in DDR5 for Crystals Dilithium and SHA3-512' (unclear; that row is about memory, and the table's memory row shows Power10 as 'DDR4 and DDR5 through OMI'). Claim check: Redbook table text on Power10 'quantum-safe readiness' conflicts with the secure-boot row and the firmware release notes. [Source, vendor docs](https://www.redbooks.ibm.com/redbooks/pdfs/sg248595.pdf) · [KB or guide](https://www.ibm.com/support/pages/ml1060053-fw106000-release-notes)
- **IBM SAN Volume Controller (SA2, SV2 and SV3)**: IBM names an ML-KEM key exchange only inside FlashCore Module 5 drives, and its Redpaper says 'At the time of writing, FCM5 (EDSFF E3.L) is supported on IBM FlashSystem 5600, IBM FlashSystem 7600, and IBM FlashSystem 9600.' The SAN Volume Controller nodes are not among them, and no IBM page names an ML-KEM key exchange for them. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.redbooks.ibm.com/redpapers/pdfs/redp5725.pdf)
- **IBM FlashSystem: Storage Virtualize (IBM Storage Virtualize 9.1.x (management GUI/REST TLS, SSH))**: IBM 'What's new in 9.1.2' page lists no post-quantum, ML-KEM or hybrid TLS item; the 9.1.3 release note (https://public.dhe.ibm.com/storage/san/sanvc/release\_notes/913\_releasenotes.html) also has none. An IBM Community user post (December 29, 2025, https://community.ibm.com/community/user/question/quantum-safe-flashsystem) reports v9.1.1 shows OpenSSH 8.7 and TLS 1.3 with X25519 not X25519MLKEM768, with no IBM reply; a user later filed an IBM Ideas request. IBM's roadmap puts TLS, IPsec and SSH PQC key exchange 'in 2027'. [Source, vendor docs](https://www.ibm.com/docs/en/flashsystem-9x00/9.1.2?topic=guide-whats-new-in-912) · [KB or guide](https://public.dhe.ibm.com/storage/san/sanvc/release_notes/913_releasenotes.html)
- **IBM Storage: Scale, Ceph, DS8000 (IBM Storage Scale System 6000; IBM Storage Ceph; IBM Storage DS8000)**: IBM's roadmap lists these three with 'IBM FlashCore Module with built-in NIST PQC algorithms and FIPS 140-3 validation in progress'. Per the FlashCore Redpaper FCM5 ships only in FlashSystem 5600, 7600 and 9600, and FCM is not a Ceph component. No IBM page documents ML-KEM or ML-DSA in Storage Scale or Ceph software (TLS or management). Claim check: IBM's roadmap describes built-in NIST PQC across Scale System 6000, DS8000 and Ceph through FlashCore Module; IBM's FlashCore Redpaper names FCM5 PQC for FlashSystem 5600, 7600 and 9600. [Source, vendor docs](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)
- **IBM Cloud (IBM Cloud Hyper Protect Crypto Services; IBM Cloud Key Management Services)**: Hyper Protect Crypto Services product page mentions no PQC (it lists FIPS 140-2 Level 3, and Level 4 'under NIST certification' for Dedicated). IBM Cloud quantum-safe page (https://www.ibm.com/products/cloud/quantum-safe) says only 'IBM Cloud Key Management Services have been validated for PQC readiness' and names a transition 'beginning in 2027'. Algorithms and service names not given. Claim check: IBM Cloud's quantum-safe page says 'IBM Cloud Key Management Services have been validated for PQC readiness'. It names no PQC algorithm. [Source, vendor docs](https://ibm.com/products/hyper-protect-crypto) · [KB or guide](https://www.ibm.com/products/cloud/quantum-safe)
- **IBM WebSphere and integration (IBM WebSphere Application Server; WebSphere Liberty; App Connect Enterprise; DataPower Gateway; Verify Identity Access)**: IBM roadmap: 'IBM software products that already offer PQC readiness today include Red Hat Enterprise Linux 10, IBM WebSphere Application Server, IBM WebSphere Liberty, IBM App Connect Enterprise, IBM DataPower Gateway and IBM Verify Identity Access.' No feature, algorithm, version or setting documented in any IBM page found. Liberty and WAS on IBM Java 8 SR8 FP55 inherit the Java hybrid group only if their JSSE provider is used (not verified). Claim check: 'Already offer PQC readiness' is stated without any algorithm, version or setting. [Source, vendor docs](https://www.ibm.com/downloads/documents/us-en/18acdc5b28e51b8b)
