# Thales

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Key management. Scope: Thales Luna HSMs, CipherTrust Manager and High Speed Encryptors. Imperva has its own entry.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/thales.csv](../data/vendors/thales.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

Checking a specific model or part number? See [Thales part numbers](thales-part-numbers.md).

## Available now

### Luna Network HSM 7

- **Root of trust · ML-KEM, ML-DSA, HashML-DSA**. Models: Luna Network HSM 7 (appliance running Luna HSM firmware 7.x); Luna 7. From Firmware 7.9.0. Opt-in: has to be turned on. Waiting on FIPS validation. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update the Network HSM to Luna HSM Firmware 7.9.3 (7.9.0 minimum) and Luna HSM Client 10.9.4, then have applications call the ML-KEM and ML-DSA mechanisms; keep FIPS-approved configuration only if your auditor accepts firmware that is not yet on the CMVP certificate.
  **Claim check:** Thales blog calls Luna HSM v7.9 a 'certified solution' while saying FIPS 140-3 validation is 'in progress'; the PQC firmware (7.9.x) is not yet on a published Luna 7 CMVP certificate.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204) including HashML-DSA and external-mu variants
  Notes: Firmware 7.9.0 (released July 2025) adds PKCS#11 mechanisms CKM\_ML\_KEM and CKM\_ML\_DSA families; applications must call them. Not default behavior. ML-KEM and ML-DSA private keys could not be wrapped in 7.9.0 and can in 7.9.1. Mechanisms are listed as FIPS approved in FIPS approved configuration (HSM policy 12 / partition policy 43 set to 0), but the Luna 7 FIPS 140-3 certificate #4684 lists only firmware 7.8.4 and 7.8.5, which predate PQC; the 7.9.2 notes call 7.9.2 'the next candidate for FIPS 140 certification'. Runs in HSM firmware (CAVP firmware library, per the T-Series policy for the same family); Thales publishes no Luna 7 PQC throughput figures; its Luna 8 migration brief claims 'up to 100x faster PQC operations' with no stated baseline. It also needs Luna HSM Client 10.9.0 and Appliance Software 7.9.0.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/firmware/7-9-0.htm) · [Announcement](https://cpl.thalesgroup.com/blog/encryption/luna-hsm-pqc-quantum-safe-encryption) · [KB or guide](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/sdk/mechanisms/CKM_ML_DSA.htm)
- **Firmware signing · LMS**. Models: Luna Network HSM 7; Luna 7. From Firmware 7.8.9. Opt-in: has to be turned on. Waiting on FIPS validation. PQC only, no classical algorithm. Runs in software. How to get it: firmware update.
  What to do: Update to Luna HSM Firmware 7.8.9 or newer if you need CNSA 2.0-style firmware or code signing, and plan for LMS private keys that cannot be backed up.
  Vendor's wording: LMS and HSS (NIST SP 800-208 stateful hash-based signatures)
  Notes: Firmware 7.8.9 (released March 2025) adds CKM\_HSS and CKM\_HSS\_KEY\_PAIR\_GEN. The CKM\_HSS page lists it as FIPS approved. HSS/LMS private keys cannot be cloned or backed up (per the 7.9.2 and 7.9.3 notes), so plan key custody around that. Hash-based, so not a lattice scheme. Stateful: leaf-index state must be managed. Multi-part signing needs firmware 7.9.1.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/firmware/7-8-9.htm) · [Announcement](https://cpl.thalesgroup.com/sites/default/files/content/solution_briefs/quantum-safe-thales-luna-hsms-pqc-readiness-sb.pdf) · [KB or guide](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/sdk/mechanisms/CKM_HSS.htm)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: Luna Network HSM 7 (client-to-appliance NTLS link); Luna 7. From Firmware 7.9.2. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update to Appliance Software 7.9.1 or newer and use 'sysconf tls groups' to require a hybrid or ML-KEM group; confirm clients negotiate it.
  Vendor's wording: TLS groups MLKEM512, MLKEM768, MLKEM1024, SecP256r1MLKEM768, X25519MLKEM768, SecP384r1MLKEM1024
  Notes: Appliance Software 7.9.1 (released February 2026) adds LunaSH 'sysconf tls groups set/show/reset' and a REST groupList for NTLS so an administrator can restrict NTLS to PQC groups. The release notes list hybrid and pure ML-KEM groups. The notes do not say whether PQC groups are enabled by default or how this interacts with FIPS mode. The client side needs a build that offers these groups; Client 10.9.4 is the current one. Appliance Software 7.9.1 includes Luna HSM Firmware 7.9.2.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/appliance/7-9-1.htm)
- **SSH**. Models: Luna Network HSM 7 (appliance administration SSH); Luna 7. From Luna Appliance Software 7.9.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Update to Appliance Software 7.9.1 or newer and ask Thales support which SSH key-exchange algorithm is enabled and whether it is hybrid.
  Vendor's wording: Not named in the release notes ('PQC algorithms' for SSH traffic)
  Notes: The 7.9.1 notes say only 'Luna Network HSM 7 now supports PQC algorithms to ensure security of SSH traffic.' The exact key-exchange algorithm, whether it is hybrid, and whether it is on by default are not stated.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/appliance/7-9-1.htm)
- **Backup transport · ML-KEM-1024, hybrid-ML-KEM**. Models: Luna Network HSM 7 (key cloning, HA sync, backup); Luna 7. From Firmware 7.9.0. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: After updating firmware and client, enable the ML-KEM CPv4 cipher suites on every HSM in the HA group so key cloning is not protected by classical ECDH alone.
  Vendor's wording: CPv4 cloning ciphers ECDH-P521-ML-KEM1024-SHA2-512, ECDH-BP512-ML-KEM1024-SHA2-512, and SHA3-512 variants
  Notes: Hybrid ECDH plus ML-KEM-1024 cipher suites protect keys cloned between application partitions (HA groups, key sync). The notes point to 'Enabling and Disabling CPv4 Cipher Suites' for customizing the list; they do not say whether the ML-KEM suites are on by default. Thales' blog describes this as 'Hybrid PQC encryption for secure key synchronization, backup, and restore'. It also needs Luna HSM Client 10.9.0, or 10.9.4 with a Backup HSM 7.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/firmware/7-9-0.htm) · [Announcement](https://cpl.thalesgroup.com/blog/encryption/luna-hsm-pqc-quantum-safe-encryption)

### Luna PCIe HSM 7

- **Root of trust · hybrid-ML-KEM, ML-DSA**. Models: Luna PCIe HSM 7; Luna 7. From Firmware 7.9.0. Opt-in: has to be turned on. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update the card to Luna HSM Firmware 7.9.3 (7.9.0 minimum) and the host to Luna HSM Client 10.9.4, then call the ML-KEM and ML-DSA mechanisms.
  **Claim check:** Thales blog calls Luna HSM v7.9 a 'certified solution' while saying FIPS 140-3 validation is 'in progress'; the PQC firmware (7.9.x) is not yet on a published Luna 7 CMVP certificate.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); ML-KEM CPv4 hybrid cloning ciphers
  Notes: Same 7.9.0 feature set as the Network HSM, delivered as a PCIe firmware package (released July 2025). Firmware 7.9.2 (February 2026) is described as the next FIPS 140 certification candidate. The PCIe index page lists FIPS 140-3 certificate #4684 for 7.8.4 and 7.8.5 only. It also needs Luna HSM Client 10.9.0 or newer.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/pci/Content/CRN/Luna/firmware/7-9-0.htm) · [Announcement](https://cpl.thalesgroup.com/blog/encryption/luna-hsm-pqc-quantum-safe-encryption) · [KB or guide](https://www.thalesdocs.com/gphsm/luna/7/docs/pci/Content/CRN/Luna/firmware/7-9-2.htm)
- **Firmware signing · LMS**. Models: Luna PCIe HSM 7; Luna 7. From Luna HSM Firmware 7.8.9. Opt-in: has to be turned on. Waiting on FIPS validation. PQC only, no classical algorithm. Runs in software. How to get it: firmware update.
  What to do: Update to Luna HSM Firmware 7.8.9 or newer for LMS/HSS signing; plan for keys that cannot be backed up.
  Vendor's wording: LMS and HSS (NIST SP 800-208)
  Notes: Firmware 7.8.9 (released March 2025) adds HSS/LMS to Luna PCIe HSM 7. Private keys cannot be backed up or cloned. Hash-based and stateful.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/pci/Content/CRN/Luna/firmware/7-8-9.htm)

### Luna USB HSM 7

- **Root of trust · hybrid-ML-KEM, ML-DSA**. Models: Luna USB HSM 7; Luna 7 (not the older Luna USB HSM G5). From Firmware 7.9.2. Opt-in: has to be turned on. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update Luna USB HSM 7 to firmware 7.9.3 and Client 10.9.4 to use PQC; stay on 7.7.3 if you must remain on the FIPS 140-3 certified version.
  **Claim check:** Thales' solution brief says Luna HSMs are 'FIPS 140-3 Level 3 validated' and lists USB among its quantum-safe options, but the certified USB firmware (7.7.3, #4962) has no PQC.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); ML-KEM CPv4 hybrid cloning ciphers
  Notes: USB firmware 7.9.2 (released February 2026) brings the ML-KEM and ML-DSA mechanisms. The FIPS 140-3 certified USB firmware is 7.7.3 under certificate #4962 (sunset 2/6/2027), which has no PQC algorithms; moving to 7.9.x leaves the certified version. 7.9.3 (September 2026) adds PQC key backup parity with the other form factors. It also needs Luna HSM Client 10.9.2 or newer.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/usb/Content/CRN/Luna/usb_firmware/7-9-2.htm) · [KB or guide](https://www.thalesdocs.com/gphsm/luna/7/docs/usb/Content/CRN/Luna/usb_firmware/7-9-3.htm)
- **Firmware signing · LMS**. Models: Luna USB HSM 7; Luna 7. From Firmware 7.9.2 (multi-part signing). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: firmware update.
  What to do: Ask Thales which USB firmware first shipped HSS if you need single-part LMS signing on an older version; use 7.9.2 or newer for multi-part.
  Vendor's wording: HSS / LMS (NIST SP 800-208)
  Notes: The USB mechanism page for CKM\_HSS lists it as FIPS approved and says multi-part signing needs 7.9.2 or newer. The USB release notes (7.7.2, 7.7.3, 7.9.2, 7.9.3) do not announce HSS, so the first USB firmware version with HSS is not stated. Older firmware supports single-part signing only.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/usb/Content/sdk/mechanisms/CKM_HSS.htm)

### Luna Backup HSM 7

- **Backup transport · ML-KEM, ML-DSA, LMS**. Models: Luna Backup HSM 7; Luna 7. From Firmware 7.9.3. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update Backup HSM 7 to firmware 7.9.3 before relying on backups of PQC keys; check that backups actually contain them.
  Vendor's wording: Backup and restore of ML-KEM and ML-DSA keys and HSS/LMS public keys; ML-KEM CPv4 cloning cipher
  Notes: Backup HSM 7 firmware 7.7.3 or older does not recognize PQC keys: non-PQC keys back up, PQC keys are skipped with an error (CKR\_ATTRIBUTE\_TYPE\_INVALID or CKR\_KEY\_TYPE\_INCONSISTENT) on V0 partitions. HSS/LMS private keys can never be backed up. Backup HSM G5 (firmware 6.28.0, October 2020) is a separate older product. It also needs Luna HSM Client 10.9.4.
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/backup_b7xx/7-9-3.htm)

### Luna HSM Client (Universal Client)

- **Other · ML-DSA**. Models: Luna HSM Client 10.9.4 (Windows KSP); Client for Luna 7 and Luna Cloud HSM. From Luna HSM Client 10.9.4. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update the Luna client to 10.9.4 on the AD CS server and HSM firmware to 7.9.x before issuing ML-DSA certificates.
  Vendor's wording: ML-DSA certificate signing through the Luna KSP (Microsoft AD CS)
  Notes: Client 10.9.4 (September 2026) says the Key Storage Provider supports ML-DSA to issue quantum-safe certificates, and that Microsoft AD CS integration with PQC on Windows Server needs this client. Needs HSM firmware that has ML-DSA (7.9.x).
  [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/client/10-9-4.htm)

### Luna 8 Network HSM

- **Root of trust · ML-KEM, ML-DSA, LMS**. Models: Luna 100, Luna 150, Luna 190; Luna 8 (new Thales HSM platform). Waiting on FIPS validation. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Evaluate Luna 8 for new PQC deployments; it is not yet FIPS 140-3 validated, so keep Luna 7 or T-Series if you need a validated module today.
  **Claim check:** Thales' brief header says 'FIPS 140-3 Level 3\*' with '\* In process', and its solution brief says 'quantum-safe from the ground up'. The NIST CMVP list has no certificate for Luna 8, and Thales describes the implementation as hardware on its custom-designed cryptographic processor.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); LMS and multi-level HSS (RFC 8554 / SP 800-208)
  Notes: Press release: 'Available now as a network appliance'. Brief lists ML-KEM, ML-DSA, LMS/HSS, 'quantum-safe HA failover', and quantum-safe hardware-to-hardware backup, and says it runs on a Thales custom-designed cryptographic processor. The migration brief claims 'up to 100x faster PQC operations' and 'up to 15x faster traditional cryptographic operations' with no stated baseline or test conditions. Brief shows 'FIPS 140-3 Level 3\*' with '\* In process'; the press release says Luna 8 'is being independently assessed'. The NIST CMVP list has no certificate for Luna 8. Luna 7 stays on sale for existing customers. Luna 8 initial release; public sources give no version.
  [Source, vendor announcement](https://cpl.thalesgroup.com/sites/default/files/content/product_briefs/luna-8-network-hsm-pb.pdf) · [Announcement](https://cpl.thalesgroup.com/about-us/newsroom/luna-8-thales-builds-cryptographic-security-ai-pqc-age)

### Luna T-Series HSM (Thales Trusted Cyber Technologies, US-made)

- **Root of trust · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Luna Network HSM T-2000, Luna Network HSM T-5000, Luna PCIe HSM T-2000 and Luna PCIe HSM T-5000; Luna T7 / T7U cryptographic module; 872-500025-001 (Luna T7 module); 875-500025-002 (Luna T7U module). From Firmware 7.15.0. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update T-2000 or T-5000 Network and PCIe HSMs to T-Series firmware 7.15.1, the FIPS 140-3 validated release (direct update from 7.11.1 is supported).
  **Claim check:** TCT's 'first PQC-enabled HSMs manufactured in the U.S. to receive FIPS 140-3 Level 3' and 'all the NSA CNSA 2.0 PQC algorithms' are accurate for ML-DSA, ML-KEM and LMS on certificate #5450; the certificate lists no SLH-DSA or XMSS and no hybrid.
  Vendor's wording: ML-KEM-512/768/1024 (FIPS 203); ML-DSA-44/65/87 (FIPS 204)
  Notes: CMVP certificate #5450 (Luna T7, FIPS 140-3 Level 3, validated 7/29/2026, sunset 7/28/2031) lists ML-KEM, ML-DSA and LMS algorithm validations for firmware 7.15.1; the security policy (rev F, January 14, 2026) says the module 'is available as a stand-alone product, the Luna PCIe HSM (T-Series)' and embedded in the Luna Network HSM (T-Series) and CipherTrust Manager k570. PQC runs in the firmware library and the hybrid firmware/hardware library inside the module boundary, with no dedicated PQC accelerator documented. T-Series is Thales TCT's US-manufactured line; its firmware numbering (7.15.x) is separate from commercial Luna 7 (7.9.x). Release notes and downloads are on the TCT Support Portal.
  [Source, vendor announcement](https://www.thalestct.com/hsm-fips140-3-validation/) · [Announcement](https://www.thalestct.com/luna-t-series-hardware-security-module-7-15-0-release-announcement/) · [KB or guide](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5450)
- **Firmware signing · LMS**. Models: Luna Network HSM (T-Series) and Luna PCIe HSM (T-Series), models T-2000 and T-5000; Luna T7 / T7U cryptographic module; 872-500025-001 (Luna T7 module); 875-500025-002 (Luna T7U module). From Firmware 7.13.0. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Runs in software. How to get it: firmware update.
  What to do: Run T-Series firmware 7.15.1 for validated LMS/HSS firmware and code signing.
  Vendor's wording: LMS and HSS (NIST SP 800-208)
  Notes: 7.13.0 (June 30, 2023) introduced LMS/HSS, which TCT says complies with SP 800-208 and PKCS#11 v3.1; certificate #5450 lists LMS KeyGen, SigGen and SigVer. 7.15.0 adds LMS trees across multiple HSMs for redundancy under SP 800-208. Hash-based and stateful. The FIPS-validated firmware is 7.15.1.
  [Source, vendor announcement](https://www.thalestct.com/luna-t-series-hardware-security-module-7-13-0-release-announcement/) · [Announcement](https://www.thalestct.com/luna-t-series-hardware-security-module-7-15-0-release-announcement/) · [KB or guide](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5450)
- **Root of trust · Kyber, Dilithium, Falcon**. Models: Luna Network HSM (T-Series) and Luna PCIe HSM (T-Series) firmware 7.13.0 to 7.13.x; Luna T-Series. From Firmware 7.13.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in software. How to get it: firmware update.
  What to do: Do not use keys or signatures made with the pre-standard algorithms in production; re-key under ML-KEM and ML-DSA on firmware 7.15.x.
  Vendor's wording: CRYSTALS-Dilithium, CRYSTALS-Kyber, FALCON (pre-standard)
  Notes: 7.13.0 shipped pre-standard implementations 'to facilitate agency and technology partner PQC testing'. These do not interoperate with final ML-KEM and ML-DSA. The 7.15.0 announcement calls itself the first release with 'fully standardized implementations'. Whether 7.15.x still offers the pre-standard mechanisms is not stated.
  [Source, vendor announcement](https://www.thalestct.com/luna-t-series-hardware-security-module-7-13-0-release-announcement/)
- **Root of trust · ML-KEM, ML-DSA, LMS**. Models: Luna Tablet HSM T-300 and Luna Backup HSM T-30B; Luna M7 cryptographic module. From Firmware 7.15.0. Opt-in: has to be turned on. Waiting on FIPS validation. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: Update to firmware 7.15.1 for PQC; keep 7.13.3 only if you need the currently validated Tablet and Backup HSM firmware.
  **Claim check:** TCT's FIPS 140-3 PQC headline covers Network and PCIe HSMs only (certificate #5450); Tablet and Backup HSM validation with PQC is still in progress.
  Vendor's wording: ML-KEM; ML-DSA; LMS/HSS
  Notes: The 7.15.0 announcement says 'This is the first Luna T-Series HSM release to provide fully standardized implementations of post-quantum cryptographic (PQC) algorithms', lists ML-KEM (FIPS 203) and covers 'Network, PCIe, and Tablet HSMs'. The 7.15.1 patch announcement does not mention ML-KEM; it says 'An update to the current FIPS 140-3 validation for the Tablet & Backup HSMs to include this release is in progress.' CMVP certificate #5300 (Luna M7, firmware 7.13.3) lists LMS but no ML-KEM or ML-DSA. Release 7.15.1 is the current one.
  [Source, vendor announcement](https://www.thalestct.com/luna-t-series-hardware-security-module-7-15-0-release-announcement/) · [KB or guide](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5300)

### CipherTrust Manager

- **TLS · ML-KEM**. Models: CipherTrust Manager k470, k570 (physical); k170v, k470v (virtual); k470 / k570 / virtual. From CipherTrust Manager 2.24.0. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade k470, k570, k170v and k470v to 2.24.0 or later, then check that your KMIP and NAE clients negotiate ML-KEM; ask Thales whether it works under the FIPS 140-3 profile.
  Vendor's wording: ML-KEM key exchange for NAE-XML and KMIP server TLS connections
  Notes: 2.24.0 'Supports ML-KEM based post-quantum cryptography (PQC) key exchange algorithm for NAE-XML and KMIP server TLS connections, enabling PQC-capable clients to establish ML-KEM based TLS sessions.' The same release adds a FIPS 140-3 Cryptographic Security Profile; the announcement does not say whether ML-KEM works inside that profile, whether it is hybrid, or whether it is on by default. Clients (CipherTrust connectors, KMIP clients) must also offer ML-KEM. The k570 embeds the Luna T7 module that has FIPS-validated ML-KEM.
  [Source, vendor announcement](https://www.thalestct.com/ciphertrust-manager-2-24-0-release-announcement/)
- **Management plane · ML-KEM**. Models: CipherTrust Manager k160 Mk I, k160 Mk II, k470, k570 (physical); k170v, k470v (virtual); k160 / k470 / k570 / virtual. From CipherTrust Manager 2.23.0 (LTS). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade cluster nodes to 2.23.0 LTS or later; this is internal cluster traffic and does not protect KMIP or NAE clients (see 2.24.0).
  Vendor's wording: ML-KEM key agreement in TLS for cluster PostgreSQL (PSQL) servers
  Notes: 2.23.0 LTS 'Added support for ML-KEM-based key agreement in TLS for CipherTrust Manager cluster PostgreSQL (PSQL) servers.' This protects node-to-node database traffic inside a cluster, not client connections. This is the only 2.23.0 PQC item listed.
  [Source, vendor announcement](https://www.thalestct.com/ciphertrust-manager-2-23-0-lts-release-announcement/)

### Thales High Speed Encryptors (HSE)

- **Other · hybrid-ML-KEM, ML-DSA, SLH-DSA**. Models: HSE network encryptors (models not named in the brief; 'feature availability may vary by HSE model and configuration'); HSE (FPGA-based). From HSE firmware 5.7.0 (for a PQC certificate as the primary certificate). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: firmware update.
  What to do: Ask Thales which HSE models run firmware 5.7.0 or later and whether the PQC mode is inside the FIPS validation.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); SLH-DSA (FIPS 205); hybrid operation
  Notes: Layer 2, 3 and 4 network encryptors. Thales's solution brief says HSE 'supports NIST-standardized PQC' with an asterisk: a quantum-resistant certificate as primary certificate is 'Available with 5.7.0 firmware and later'. It also says HSE supports 'hybrid operation as an interim bridge' and field-upgradable firmware on an FPGA. No public HSE release notes, model list or CMVP status were found, so model coverage and FIPS interaction are unknown. Not part of the Luna or CipherTrust scope; added because it is the one other Thales line with a stated PQC feature.
  [Source, vendor docs](https://cpl.thalesgroup.com/sites/default/files/content/solution_briefs/quantum-safe-network-encryption-sb.pdf)

## Planned or in preview

### Luna 8 PCIe and USB HSM

- **Root of trust**. Models: Luna 8 PCIe HSM; Luna 8 USB HSM; Luna 8. Announced ('future releases' (no date)). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: none announced.
  What to do: If you rely on PCIe or USB HSMs, keep Luna 7 firmware 7.9.3 for PQC now and ask Thales for the Luna 8 PCIe and USB dates.
  Vendor's wording: Not stated
  Notes: Thales' migration brief: 'Luna 8 is initially available as a network HSM. PCIe, USB and additional deployment options are planned for future releases.' No date.
  [Source, vendor docs](https://cpl.thalesgroup.com/sites/default/files/content/solution_briefs/luna-8-hsm-migration-sb.pdf)

### Luna T-Series HSM (Thales Trusted Cyber Technologies, US-made)

- **Root of trust · ML-KEM, ML-DSA, LMS**. Models: Luna T-Series Mini HSM; Luna M7 cryptographic module. Announced (October 14, 2026). Waiting on FIPS validation. Hybrid not stated. Key exchange: post-quantum ready. How to get it: none announced.
  What to do: Ask TCT for the Mini HSM firmware version and ship date, and confirm which PQC algorithms are inside the validated boundary.
  **Claim check:** 'FIPS 140-3 validated' Luna M7 module (certificate #5300) is validated for LMS only; ML-DSA and ML-KEM are not on that certificate.
  Vendor's wording: ML-DSA; ML-KEM; LMS/HSS
  Notes: Launch announcement on October 14, 2026; it does not give a ship date. It says the device is 'Built on Thales TCT's FIPS 140-3 validated and CNSS-approved Luna M7 Cryptographic Module'. The Luna M7 certificate #5300 lists LMS but no ML-KEM or ML-DSA.
  [Source, vendor announcement](https://www.thalestct.com/mini-hsm-launch/)

### CipherTrust Manager

- **TLS**. Models: CipherTrust Manager k160, k470, k570 (physical); k170v, k470v (virtual); k160 / k470 / k570 / virtual. From CipherTrust Manager 2.21.0. Preview (August 22, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Treat as a preview; do not rely on it for production until Thales declares it GA and names the groups.
  Vendor's wording: Post-quantum curves (named in notes only as 'post quantum cryptography curves') alongside traditional curves, via configurable TLS groups on the Web UI
  Notes: 2.21.0 'Tech Preview: Support for post quantum cryptography curves along with traditional curves via configurable TLS groups on Web interface on UI.' Algorithms are not named. Later announcements (2.22.3, 2.23.0, 2.24.0, 2.25.0) do not say the preview became GA.
  [Source, vendor announcement](https://www.thalestct.com/ciphertrust-manager-2-21-0-release-announcement/)
- **SSH**. Models: CipherTrust Manager k160, k470, k570 (physical); k170v, k470v (virtual); k160 / k470 / k570 / virtual. From CipherTrust Manager 2.21.0. Preview (August 22, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Treat as a preview; ask Thales which SSH key-exchange algorithm this is and when it is GA.
  Vendor's wording: Post-quantum key-exchange curves alongside traditional curves for the SSH interface
  Notes: 2.21.0 'Tech Preview: Support for post quantum cryptography curves along with traditional curves using Key Exchange algorithms (KEX) for SSH interface.' Algorithms are not named; no GA announcement found.
  [Source, vendor announcement](https://www.thalestct.com/ciphertrust-manager-2-21-0-release-announcement/)

## Can't be upgraded

- **Luna Network HSM and PCIe HSM (Luna 5 and 6) (SafeNet Network HSM 1700, SafeNet Network HSM 7000, SafeNet PCIe HSM 1700 and SafeNet PCIe HSM 7000 (Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6); Luna 5 and Luna 6)**: End of life; will not get Root of trust. Replace Luna 5 and 6 appliances and cards: their end of support was September 1, 2022. Thales names Luna HSM 7 as backwards compatible with Luna 5/6; Luna 7 firmware 7.9.x and Luna 8 have ML-KEM. [Source, vendor docs](https://cpl.thalesgroup.com/sites/default/files/content/solution_briefs/field_document/2020-10/time-to-migrate-to-thales-luna-hsm-7.pdf)
- **Luna Network HSM and PCIe HSM (Luna 5 and 6) (Luna SA 1700 for Government, Luna SA 7000 for Government, Luna PCI-E 1700 for Government and Luna PCI-E 7000 for Government; Luna 5 and Luna 6)**: End of life; will not get Root of trust. Move to the Luna T-Series, the successor the notice names; T-Series firmware 7.15.0 and later has ML-KEM. [Source, vendor announcement](https://www.thalestct.com/luna-hsm-for-government-end-of-sale-and-end-of-life-announcement/)
- **Luna G5 HSM for Government (Thales TCT) (Luna G5 HSMs for Government; Luna Remote Backup HSM (G5); G5; 972-500003-001; 972-500049-001; 972-500001-001; 972-500002-001; 972-500048-001; 972-500024-001)**: End of life; will not get Root of trust. Migrate G5 keys to a Luna T-Series Tablet HSM and Backup HSM, the path the notice names; support ends December 31, 2026, except under an existing contract that runs past that date. [Source, vendor announcement](https://www.thalestct.com/luna-g5-hsm-and-luna-remote-backup-hsm-g5-end-of-sale-and-last-date-of-support-announcement/)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Luna HSM 7 and T-Series (Luna Network, PCIe, USB and Backup HSM 7; Luna T-Series; Luna 7 / T-Series)**: The Luna 7 firmware, appliance and client release notes (7.8.9 through 7.9.3, Client 10.9.4), the T-Series 7.13 and 7.15 announcements, and CMVP certificates #5450 and #5300 contain no mention of SLH-DSA, SPHINCS+ or XMSS. Luna 7 and T-Series ship hash-based signing only as LMS/HSS. SLH-DSA appears only in the High Speed Encryptors brief (separate row). [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/network/Content/CRN/Luna/CRN.htm)
- **Luna USB HSM G5 and Luna Backup HSM G5 (Luna USB HSM G5; Luna Backup HSM G5; G5 (Luna 6 era))**: Inferred from absence: no PQC firmware is listed for Luna USB HSM G5 or Luna Backup HSM G5 in the Thales documentation; the vendor does not say it is unsupported. The Luna USB HSM 7 documentation home lists Luna Backup HSM G5 firmware 6.28.0 (October 2020) as its latest and treats the G5 as an older product with archived 5.x and 6.x docs. The 7.9.3 USB firmware notes say Luna USB HSM 7 firmware 7.7.3 or newer in FIPS-approved configuration disallows cloning from a Luna USB HSM G5, so G5 keys must be migrated into a Luna USB HSM 7 on firmware 7.7.2 before updating. No G5 firmware with PQC is listed. This row rests on the product being a prior generation with no PQC firmware, not on a Thales statement about PQC. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.thalesdocs.com/gphsm/luna/7/docs/usb/Content/Home_Luna.htm) · [KB or guide](https://www.thalesdocs.com/gphsm/luna/7/docs/usb/Content/CRN/Luna/usb_firmware/7-9-3.htm)
- **Luna Cloud HSM / Data Protection on Demand (Luna Cloud HSM service; Service)**: The public Luna Cloud HSM docs home and the Luna Universal Client supported-versions page have no mention of ML-KEM, ML-DSA or post-quantum. Thales' Luna 7 notes say client 10.2 and later manage Luna Cloud HSM alongside on-premises HSMs, which does not mean the cloud service offers PQC. [Source, vendor docs](https://thalesdocs.com/dpod/services/luna_cloud_hsm/index.html)
- **CipherTrust Manager (CipherTrust Manager k160 Mk I and Mk II; k160)**: Inferred from absence: the 2.24.0 announcement (the ML-KEM TLS release) lists only k470, k570, k170v and k470v; 2.23.0 LTS listed k160 Mk I and Mk II too. Thales TCT announced end of sale for k160 Mk I (Standard and High Assurance) on September 1, 2026: last order date September 30, 2027, last date of support September 30, 2030. No Thales text says the k160 will not get PQC. [Source, vendor announcement](https://www.thalestct.com/ciphertrust-manager-k160-mk-i-end-of-sale-and-last-date-of-support-announcement/) · [Announcement](https://www.thalestct.com/ciphertrust-manager-2-24-0-release-announcement/)
- **CipherTrust Data Security Platform (Transparent Encryption, Application Data Protection, tokenization, Cloud Key Management, Data Discovery) (CipherTrust Data Security Platform agents and connectors; Software)**: Thales' July 2026 quantum-safe brief says the platform 'supports quantum-safe key establishment in TLS servers and application environments using KEM-based key exchange'. The only concrete PQC items found are in CipherTrust Manager (rows above). No public release note was found for Transparent Encryption, Application Data Protection, tokenization or Cloud Key Management that names ML-KEM, ML-DSA or any other PQC algorithm. Bulk data encryption stays AES; the PQC question is the key exchange protecting keys in transit. Claim check: Thales's solution brief says the platform 'supports quantum-safe key establishment in TLS servers' but the only dated release notes found name ML-KEM on two CipherTrust Manager server interfaces; no agent or connector is named. [Source, vendor docs](https://cpl.thalesgroup.com/sites/default/files/content/solution_briefs/quantum-safe-security-data-identities-networks-sb.pdf)
