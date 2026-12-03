# Fortanix

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Key management.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/fortanix.csv](../data/vendors/fortanix.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Data Security Manager (DSM)

- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: DSM on-premises cluster (appliance and software nodes); FX2200 Series II (Series 2) and FX3400/FX3500 (Series 3) appliances; DSM software packages. From DSM 5.7. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: On-prem DSM: upgrade to 5.7 or later (5.9 is the latest release notes found), set a hybrid group in the cluster TLS config, restart, then verify with OpenSSL 3.5+; classical leg stays in place if the lattice leg is later weakened.
  Vendor's wording: TLS 1.3 hybrid groups X25519MLKEM768, SECP256R1MLKEM768, SECP384R1MLKEM1024 (client-to-cluster TLS)
  Notes: Set via PATCH /admin/v1/cluster?future=1; cluster restart required; page says applies only to on-premises DSM, TLS 1.3 only, client must support the group; handshakes\_per\_million below 1000000 means only a share of handshakes use the group. Check with OpenSSL 3.5.0+ s\_client -groups X25519MLKEM768. Default is not stated on the page (opt-in inferred from needing configuration). FIPS-mode interaction and node-to-node traffic not addressed. No published TLS handshake performance figure. 5.7 upgrade needs 5.4 Patch 4 or 5.6 Patch 2 first, Fortanix Support on call, BIOS check, no downgrade; notes warn of possible RSA/EC performance degradation. Latest on-prem notes seen: 5.9 (Aug 7, 2026) and a 5.11 Kubernetes upgrade page (Nov 17, 2026). The 5.7 notes list the groups as extending 'existing support'; the release that first added them is not stated.
  [Source, vendor docs](https://support.fortanix.com/docs/5-7-may-25-2026) · [KB or guide](https://support.fortanix.com/docs/configure-tls-and-post-quantum-key-exchange-in-dsm)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: DSM key objects: ML-KEM (MlKem); All DSM deployments (software feature). From DSM 4.37. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use the MlKem key type (not MlKemBeta); for session key exchange use the hybrid TLS groups, not ML-KEM alone; ask Fortanix for lattice-risk guidance and FIPS status of ML-KEM.
  **Claim check:** Fortanix's February 25, 2025 press release says it "has incorporated the full suite of CNSA 2.0 algorithms into its data encryption and key management platform, and now supports: LMS, XMSS, AES, SHA, CRYSTALS-Kyber (ML-KEM), CRYSTALS-Dilithium (ML-DSA)". The DSM 4.37 release notes (March 28, 2025, "SaaS only") say "Fortanix DSM now supports the standard algorithms for ML-DSA and ML-KEM ... and they replace the previously available ML-DSA (beta) and ML-KEM (beta) security objects." CMVP certificate #5555 (Fortanix DSM Appliance, https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5555) lists LMS and no ML-KEM or ML-DSA.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024: key generation, encapsulation, decapsulation (FIPS 203)
  Notes: ML-KEM and ML-DSA are lattice-based; no Fortanix statement about the module-lattice research Anthropic published on November 30, 2026 was found (one search, December 3, 2026). Beta objects (MlKemBeta) are deprecated and not backward compatible. ML-KEM is not in the FIPS 140-3 certificate #5555 algorithm list nor in the Strict FIPS mode algorithm page (which lists only AES, SHA-2/3, ECDSA, RSA). Performance in 5.9 notes: Series 3 1-node 1,702 encaps/s and 1,713 decaps/s; Series 2 3-node 1,237 and 1,131. Runs in software inside the DSM Intel SGX enclave, not a separate crypto accelerator. SaaS only, March 28, 2025; on-premises release not stated (5.0 notes of May 27, 2025 list ML-KEM benchmarks on Series 2).
  [Source, vendor docs](https://support.fortanix.com/docs/4-37-march-28-2025) · [Announcement](https://www.fortanix.com/company/pr/2025/02/fortanix-enhances-data-first-security-platform-to-secure-against-escalating-ai-and-quantum-computing-threats) · [KB or guide](https://support.fortanix.com/docs/dsm-algorithm-support)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: DSM key objects: ML-DSA (MlDsa); All DSM deployments (software feature). From DSM 4.37. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use the MlDsa key type; plan to add or switch to SLH-DSA, LMS or XMSS for long-lived signatures if you need non-lattice assurance; ask Fortanix for FIPS status of ML-DSA.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87; pure and hash variants, external mu, hedged and deterministic (FIPS 204); hash variant with SHA256/SHA512
  Notes: ML-KEM and ML-DSA are lattice-based; no Fortanix statement about the module-lattice research Anthropic published on November 30, 2026 was found (one search, December 3, 2026). MlDsaBeta deprecated and not backward compatible. Not in FIPS 140-3 certificate #5555 algorithm list. REST: MlDsaMode incl. MlDsaExternalMu on sign/verify (5.7). SaaS only, March 28, 2025; beta first in 4.33 (October 7, 2024). HashML-DSA in 5.6 (February 26, 2026), external mu in 5.7 (May 25, 2026); on-premises first release not stated.
  [Source, vendor docs](https://support.fortanix.com/docs/4-37-march-28-2025) · [Announcement](https://www.fortanix.com/company/pr/2025/02/fortanix-enhances-data-first-security-platform-to-secure-against-escalating-ai-and-quantum-computing-threats) · [KB or guide](https://support.fortanix.com/docs/dsm-algorithm-support)
- **Other · SLH-DSA**. Models: DSM key objects: SLH-DSA; All DSM deployments (software feature). FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Ask Fortanix which DSM version added SLH-DSA on your deployment, then use it where lattice signatures are not acceptable.
  Vendor's wording: SLH-DSA pure and hash variants, all FIPS 205 parameter sets (SHA2/SHAKE, 128/192/256, s and f)
  Notes: Resting only on the algorithm support page; the version that added it and whether it is SaaS-only or on-prem was not found. Not in the Strict FIPS mode page or FIPS 140-3 certificate #5555. Hash-based, so outside the lattice disclosure. Listed on the DSM algorithm support page, but no release note in 4.37, 5.0, 5.5, 5.6, 5.7, 5.8 or 5.9 mentions it.
  [Source, vendor docs](https://support.fortanix.com/docs/dsm-algorithm-support)
- **Other · LMS**. Models: DSM key objects: LMS (HSS); All DSM deployments; benchmarked on Series 2 and Series 3. From DSM 5.0. Works in FIPS mode. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use LMS for firmware and software signing needing hash-based assurance; manage state and backups per SP 800-208.
  Vendor's wording: LMS/HSS (L=1 or 2), LMS\_SHA256\_M{24,32}\_H{5,10,15,20}, LMOTS incl. N24\_W4 (NIST SP 800-208): keygen, sign, verify
  Notes: LMS KeyGen/SigGen/SigVer are in FIPS 140-3 certificate #5555 (A5344) for firmware 4.28.2471. winternitz\_width keygen is REST API only in 5.7. Stateful scheme: key state must be protected. 5.9 notes: Series 3 L1 5 Node 24 about 114.5 sign ops/s, L1 10 Node 24 about 3.6; Series 2 138 and 4.9 (5.7/5.8 tables). Hash-based, outside the lattice disclosure. Present in the 5.0 notes (May 27, 2025, benchmarks); LMOTS\_SHA256\_N24\_W4 and winternitz\_width in 5.7.
  [Source, vendor docs](https://support.fortanix.com/docs/5-7-may-25-2026) · [Announcement](https://www.fortanix.com/company/pr/2025/02/fortanix-enhances-data-first-security-platform-to-secure-against-escalating-ai-and-quantum-computing-threats) · [KB or guide](https://support.fortanix.com/docs/dsm-algorithm-support)
- **Other · XMSS**. Models: DSM key objects: XMSS; All DSM deployments (software feature). From DSM 4.37. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: On-prem: confirm the DSM version that carries XMSS; use for firmware/software signing if you prefer XMSS to LMS.
  Vendor's wording: XMSS single tree, XMSS-SHA2\_{10,16}\_{192,256} (NIST SP 800-208): keygen, sign, verify
  Notes: Not in FIPS 140-3 certificate #5555 algorithm list (only LMS among hash-based). Stateful scheme. Hash-based, outside the lattice disclosure. SaaS only, March 28, 2025; on-premises release not stated.
  [Source, vendor docs](https://support.fortanix.com/docs/4-37-march-28-2025) · [Announcement](https://www.fortanix.com/company/pr/2025/02/fortanix-enhances-data-first-security-platform-to-secure-against-escalating-ai-and-quantum-computing-threats) · [KB or guide](https://support.fortanix.com/docs/dsm-algorithm-support)

### DSM Appliance (FIPS 140-3 validation)

- **Root of trust · ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS**. Models: FX2200-II-TN-F, FX2200-II-SXN-F, FX3400-T, FX3400-F, FX3500-T, FX3500-F; Series 2 and Series 3; FX2200-II-TN-F; FX2200-II-SXN-F; FX3400-T; FX3400-F; FX3500-T; FX3500-F. From Firmware 4.28.2471. Waiting on FIPS validation. Hybrid not stated. Runs in hardware. How to get it: not stated.
  What to do: If you need validated PQC, ask Fortanix when ML-KEM and ML-DSA enter a FIPS 140-3 validation; running DSM 5.x puts you on a newer firmware than the validated 4.28.2471.
  **Claim check:** Fortanix solution page and the FX3400 datasheet footnote ('Certification Pending') lag the NIST record; and the 'full suite of CNSA 2.0 algorithms' claim is not backed by validation: only LMS is in the certificate.
  Vendor's wording: Among PQC only LMS KeyGen/SigGen/SigVer; ML-KEM, ML-DSA, SLH-DSA, XMSS not listed
  Notes: CMVP certificate #5555, FIPS 140-3 Level 3, Active, sunset 10/18/2031, validated 10/19/2026 (Acumen Security); security policy dated 3/31/2026. Validated firmware is 4.28.2471, so later DSM releases carrying ML-KEM/ML-DSA/hybrid TLS are not themselves in the certificate; 'pending-validation' is inferred from the algorithm list, Fortanix did not state a pending item. The earlier FX2200 Series II certificate #4139 (FIPS 140-2, firmware 3.6.20) is on NIST's Historical list. This is the validated firmware in CMVP certificate #5555; DSM 5.x is newer.
  [Source, vendor docs](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5555) · [KB or guide](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5555.pdf)

### DSM hardware appliance

- **Other · hybrid-ML-KEM, ML-DSA, LMS**. Models: FX2200 Series II (Series 2); Series 2 (Intel Xeon E-2176G, Intel SGX); FX2200-II-T-F; FX2200-II-SX-F; FX2200-II-TN-F; FX2200-II-SXN-F. From DSM 5.x (5.9 release notes still benchmark Series 2 PQC). Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Series II nodes can take PQC through a DSM software upgrade to 5.7+; no new hardware needed, but confirm the BIOS level with Fortanix Support first.
  **Claim check:** Datasheet still reads 'FIPS 140-2 level-3 compliant' while the FIPS 140-2 certificate (#4139) is Historical.
  Vendor's wording: ML-KEM, ML-DSA, LMS, hybrid TLS via DSM software; no hardware PQC engine
  Notes: PQC is a DSM software update on this hardware; 5.9 notes show ML-KEM 1,237 encaps/s and 1,131 decaps/s (3-node) and LMS on Series 2. Part numbers from FIPS certificates #4139/#5555. FIPS 140-3 certificate #5555 includes FX2200-II-TN-F and -SXN-F; -T-F and -SX-F appear only in the historical FIPS 140-2 certificate #4139. No Fortanix end-of-sale or end-of-support notice for Series II was found. Upgrades need Fortanix Support on call and a BIOS check; no downgrade.
  [Source, vendor docs](https://support.fortanix.com/docs/5-9-dsm-august-8-2026) · [KB or guide](https://support.fortanix.com/docs/fortanix-data-security-manager-fx2200-hardware-guide)
- **Other · hybrid-ML-KEM, ML-DSA, LMS**. Models: FX3400 and FX3500 (Series III / Series 3); Series 3 (Intel Xeon Silver 4410T / Gold, Intel SGX); FX3400-T; FX3400-F; FX3500-T; FX3500-F. From DSM 5.x (Series 3 benchmarks in 5.6 through 5.9 notes). Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Series 3 nodes take PQC through a DSM software upgrade; no new hardware needed.
  **Claim check:** FX3400 datasheet lists 'FIPS 140-3 Level 3\*' with '\* Certification Pending'; NIST certificate #5555 (Active, October 19, 2026) now covers FX3400-T/-F.
  Vendor's wording: ML-KEM, ML-DSA, LMS, hybrid TLS via DSM software; no hardware PQC engine
  Notes: Series 3 is FX3400 per the datasheet filename; FX3500 appears only in the FIPS 140-3 security policy and the FX3400 security guide, no FX3500 datasheet was found. FX3400 datasheet lists no PQC and no part numbers (part numbers here come from the NIST security policy). 5.9 notes: ML-KEM 1,702 encaps/s and 1,713 decaps/s (1 node). FX3400 BIOS updates ship in 5.9 (11.13.FP01).
  [Source, vendor docs](https://support.fortanix.com/docs/5-9-dsm-august-8-2026) · [KB or guide](https://www.fortanix.com/resources/datasheets/fortanix-hsm-fx3400-appliance)

### DSM client libraries

- **Other · ML-DSA**. Models: Fortanix PKCS#11 library 3.2; Client side. From DSM 5.7 (May 25, 2026): PKCS#11 3.0 upgraded to 3.2. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update the PKCS#11 client to the 5.7-era library to use ML-DSA keys held in DSM.
  Vendor's wording: ML-DSA via PKCS#11
  Notes: Only ML-DSA is named for PKCS#11; no ML-KEM, SLH-DSA or LMS mention found for this library.
  [Source, vendor docs](https://support.fortanix.com/docs/5-7-may-25-2026)
- **Other · ML-DSA**. Models: Fortanix CNG provider and CNG/EKM; Client side (Windows). From 5.8.2962 (July 9, 2026) ML-DSA; 5.10.2980 (September 28, 2026) AD CS ML-DSA CAs. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update the CNG provider to 5.10.2980 or later before issuing ML-DSA-signed CAs from AD CS.
  Vendor's wording: ML-DSA in the CNG provider; Windows Server 2025 AD CS Certificate Authorities signed with ML-DSA keys held in DSM
  Notes: The 5.8.2962 changelog entry links to a 5.7 docs page, so that link may be off. No ML-KEM or hybrid entries in the changelog. The 5.8 release notes also add an ML-DSA CSR (PKCS#10) plugin. Latest changelog entry seen: 5.11.2991 (November 16, 2026).
  [Source, vendor docs](https://support.fortanix.com/docs/cng-ekm-changelog)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Key Insight (Fortanix Armor platform)

- **Crypto inventory**. Models: Key Insight PQC Central; SaaS (EU and North America regions). From n/a. How to get it: not stated.
  What to do: Use PQC Central to inventory keys and certificates across connected key stores; do not treat the score as proof that network traffic uses hybrid key exchange.
  **Claim check:** Fortanix calls Armor the 'only platform for end-to-end PQC readiness'; the documented scope is key/certificate metadata inventory and scoring, and the score counts keys, not session key exchange.
  Vendor's wording: Scans keys, certificates and resources; labels each PQC ready or PQC vulnerable; Quantum Readiness Score (percent of keys resistant to quantum attacks)
  Notes: Sources named: AWS KMS, Azure Key Vault, GCP Cloud KMS, OCI Vault, Fortanix DSM, HashiCorp Vault, CyberArk, on-prem databases and file systems, manual import. Detection is from key and certificate metadata. CBOM export is not documented in the pages read. The docs do not state a general availability date or limitations. 'BSI crypto cadaster' fit is a vendor blog claim only. It does not assess live protocol handshakes as far as the docs show.
  [Source, vendor docs](https://support.fortanix.com/docs/fortanix-key-insight-pqc-central-concepts) · [Announcement](https://www.fortanix.com/company/pr/2025/06/fortanix-announces-pqc-central-to-accelerate-post-quantum-readiness) · [KB or guide](https://support.fortanix.com/docs/fortanix-key-insight-overview)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Data Security Manager (DSM) (DSM SaaS; Fortanix-operated)**: The Fortanix page states the PQC TLS configuration 'is applicable only to Fortanix DSM on-premises deployments'. It does not say SaaS will not get it. [Source, vendor docs](https://support.fortanix.com/docs/configure-tls-and-post-quantum-key-exchange-in-dsm)
- **DSM hardware appliance (FX2200 Series I; Series 1 (Intel Xeon E3 with SGX; datasheet lists Ubuntu Linux 16.04))**: No Fortanix statement that Series I can or cannot run DSM 5.x or the PQC features; no end-of-life or end-of-support notice found. Hardware guide, RMA page and release notes cover only FX2200 Series II and FX3400. DSM 5.0 moved the appliance OS to Ubuntu 24.04. Not recorded as not-supported because Fortanix has not said so. [Source, vendor docs](https://www.fortanix.com/resources/datasheets/fortanix-runtime-encryption-appliance-fx2200-series-i)
- **Data Security Manager (DSM) (DSM on-premises before 5.7 (4.x and 5.0 to 5.6); Series 2/3 appliances and software nodes)**: 5.7 notes require starting from 5.4 Patch 4 or 5.6 Patch 2; 5.0 requires 4.36 Patch 1 first. No Fortanix end-of-life schedule for DSM versions was found (searched support site). ML-DSA pre-hash arrived in 5.6, hybrid TLS in 5.7 (as listed). Key exchange: not post-quantum ready. [Source, vendor docs](https://support.fortanix.com/docs/5-7-may-25-2026) · [KB or guide](https://support.fortanix.com/docs/5-0-may-27-2025)
- **Confidential Computing Manager (Armor platform) (Fortanix Confidential Computing Manager (CCM); Cloud service; Intel SGX and Intel TDX nodes)**: The CCM overview and the SaaS vs on-premises feature matrix (19 rows) have no PQC, TLS or attestation-algorithm rows. Attestation and enclave-to-service TLS algorithms not documented in these pages. [Source, vendor docs](https://support.fortanix.com/docs/what-is-fortanix-confidential-computing-manager) · [KB or guide](https://support.fortanix.com/docs/fortanix-ccm-feature-support-matrix-saas-vs-on-premises)
