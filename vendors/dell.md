# Dell

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Servers, Storage. Scope: Data-center products only: PowerEdge servers, storage, data protection and networking. PCs and other end-user devices are out of scope.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/dell.csv](../data/vendors/dell.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### PowerEdge servers (Emulex SecureHBA)

- **Root of trust · LMS**. Models: Broadcom Emulex LPe38102 64G SecureHBA; 17G PowerEdge (tested platform); Factory 406-BBXT (full height), 540-BFRS (low profile); customer kit 406-BBXR (full height), 540-BFSL (low profile). Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in hardware. How to get it: new hardware needed.
  What to do: If your PowerEdge has an Emulex LPe38102 SecureHBA, Broadcom documents an LMS silicon root of trust; Dell publishes no minimum firmware version, so ask Dell or Broadcom.
  Vendor's wording: LMS silicon root of trust
  Notes: Broadcom's press release (about Everpure arrays, not Dell) describes the Emulex SecureHBA as using an LMS silicon root of trust; says over 120,000 shipped on OEM server platforms. Dell-commissioned Tolly report (August 1, 2025) tested the LPe38102 in Dell 17G PowerEdge with iDRAC 10 and says iDRAC 10 blocked unauthenticated firmware on the HBA. Broadcom describes the product; Dell has not published a minimum firmware version. Dell part numbers are from Broadcom's Dell-branded adapter brief (March 2025), which lists the LPe38102 under 17G PowerEdge options and states PQC is available on LPe38102/LPe37102 SecureHBAs.
  [Source, third party](https://www.nasdaq.com/press-release/broadcom-delivers-worlds-first-end-end-pqc-safe-flight-network-encryption-solution) · [KB or guide](https://docs.broadcom.com/doc/BC00-0428EN)
- **Other · ML-KEM-1024, ML-DSA-87**. Models: Broadcom Emulex LPe38102 64G SecureHBA; 17G PowerEdge (tested platform); Factory 406-BBXT (full height), 540-BFRS (low profile); customer kit 406-BBXR (full height), 540-BFSL (low profile). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: new hardware needed.
  What to do: Use an Emulex LPe38102 SecureHBA in the PowerEdge host and an EDIF-capable adapter or target port at the other end; no firmware-only path for hosts without a SecureHBA.
  Vendor's wording: Fibre Channel in-flight encryption: AES-GCM-256; session keys negotiated with ML-KEM-1024 and ML-DSA-87; PQC support for SPDM 1.4 (Broadcom)
  Notes: Broadcom states FC-SP-3 based session encryption, fully offloaded. Both Fibre Channel endpoints need EDIF-capable adapters (WWT footnote). Algorithms are Broadcom's description of the adapter; Tolly (Dell-commissioned, 2025) says it supports CNSA 2.0 including PQC. Dell part numbers are from Broadcom's Dell-branded adapter brief (March 2025), which lists the LPe38102 under 17G PowerEdge options and states PQC is available on LPe38102/LPe37102 SecureHBAs. Performance: Broadcom says in-flight encryption is fully offloaded with no impact on server or storage CPU; StorageReview (tested on an Everpure array, not Dell) measured no measurable performance penalty. No Dell figures found.
  [Source, third party](https://www.nasdaq.com/press-release/broadcom-delivers-worlds-first-end-end-pqc-safe-flight-network-encryption-solution) · [KB or guide](https://docs.broadcom.com/doc/BC00-0428EN)
- **Other · ML-KEM-1024, ML-DSA-87, LMS**. Models: Emulex LPe37102 SecureHBA 32GFC dual-port (Dell-branded); 17G PowerEdge; Factory 406-BBXQ (full height), 406-BCBY (low profile); customer kit 406-BBXS (full height), 540-BFSM (low profile). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: new hardware needed.
  What to do: For a 17G PowerEdge needing PQC in-flight Fibre Channel encryption at 32G, order the Emulex LPe37102 SecureHBA using the Dell part numbers listed.
  **Claim check:** The brief names ML-KEM-1024 only under SPDM endpoint authentication and lists AES-GCM-256 for in-flight encryption; the in-flight key negotiation algorithm is stated only in Broadcom's March 19, 2026 press release, for SecureHBAs generally.
  Vendor's wording: Post-quantum SPDM authentication (ML-KEM-1024, ML-DSA-87), LMS silicon root of trust, AES-GCM-256 in-flight encryption (per Broadcom product brief)
  Notes: Broadcom's Dell-branded adapter brief (file dated March 31, 2025) lists the 32GFC dual-port LPe37102 as a Gen 7 SecureHBA under 17G PowerEdge options and says PQC is available on LPe38102/LPe37102 SecureHBAs. The brief is Broadcom-published; Dell has no separate statement found. Performance: no throughput figure in the brief (it cites 10 million IOPS for 64GFC SecureHBAs, not an encryption-on figure).
  [Source, third party](https://docs.broadcom.com/doc/BC00-0428EN) · [KB or guide](https://docs.broadcom.com/doc/Emulex-SecureHBA-Fibre-Channel-Adapters-PB)

### PowerStore

- **Other**. Models: PowerStore Gen 3 with 32/64 Gb Fibre Channel network cards (EDIF-capable); Gen 3. From PowerStoreOS 5.1. On by default. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: software update.
  What to do: Upgrade PowerStore Gen 3 to PowerStoreOS 5.1 and use 32/64 Gb FC network cards plus EDIF-capable SecureHBA adapters on hosts; older generations are not covered.
  **Claim check:** Says 'post-quantum-ready' and 'NIST-standardized post-quantum algorithms' without naming the key-exchange algorithm; ML-KEM-1024 appears only in press coverage, not in a Dell document I could open.
  Vendor's wording: Hardware-encrypted FC sessions using AES-256; session keys negotiated with NIST-standardized post-quantum algorithms (names not given on this page)
  Notes: Partner article contributed by Dell (November 24, 2026) says PowerStoreOS 5.1 is a non-disruptive update at no additional cost and encryption is always on with no external key manager. Footnotes: Gen 3 32/64 Gb FC network cards only; EDIF-capable FC adapters at both endpoints. Dell primary release notes not found, so GA is taken from this partner page. Performance: Dell-written text says encryption is hardware offloaded with 'no performance impact'; no figures given.
  [Source, third party](https://www.wwt.com/article/partner-pov-powerstore-advances-pqc-readiness-with-end-to-end-encryption) · [Announcement](https://itwire.com/business-it-news/security/dell-technologies-strengthens-cybersecurity-and-resilience-across-ai-environments-identity-and-infrastructure)
- **Other**. Models: PowerStore Gen 3 (replication over Fibre Channel); Gen 3. From PowerStoreOS 5.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: software update.
  What to do: Run PowerStoreOS 5.1 on Gen 3 clusters with SecureHBA FC cards at both ends; IP-based replication is not covered.
  **Claim check:** Says hardware-based encryption of replication traffic and names no key-exchange algorithm for it; do not assume the replication link uses a post-quantum KEM.
  Vendor's wording: Hardware-based encryption of FC replication traffic (algorithm names not stated on this page)
  Notes: WWT blog (November 24, 2026): covers block and file data across asynchronous, synchronous and metro sessions; needs SecureHBA FC cards at both ends and replication over Fibre Channel; IP-based replication is not covered. Blog says Dell describes session key negotiation as using NIST-standardized post-quantum algorithms. Dell primary release notes not found.
  [Source, third party](https://www.wwt.com/blog/powerstoreos-51-nas-server-migration-three-site-replication-and-encrypted-fibre-channel)

### Dell BSAFE (library used in Dell software)

- **Other · ML-DSA, LMS**. Models: BSAFE Crypto Module Quantum-Resistant Plugin 3.0.1 (for BSAFE Crypto Module for C). From 3.0.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Relevant only to Dell software built on BSAFE Crypto Module for C; use plugin 3.0.1 or later for ML-DSA and LMS verification and ask Dell which products bundle it.
  **Claim check:** Dell's storage blog says BSAFE has ML-KEM and ML-DSA support, but this plugin's advisory lists only ML-DSA and LMS verification, so the plugin gives no ML-KEM key exchange.
  Vendor's wording: ML-DSA (FIPS 204) key generation, signing and verification; LMS (SP 800-208) signature verification
  Notes: Advisory first published November 26, 2024, last modified September 18, 2026; unclear which date is the 3.0.1 release. ML-KEM and hybrid modes are not mentioned. Toolkit for developers, not a PowerEdge or storage setting; no product mapping published.
  [Source, vendor docs](https://www.dell.com/support/kbdoc/en-us/000253327/dell-bsafe-crypto-module-quantum-resistant-plugin-3-0-1-release-advisory)
- **Other · ML-DSA, LMS**. Models: Dell BSAFE Crypto Module for Java (CMVP certificate 5361). Default not stated. Works in FIPS mode. Hybrid not stated. Runs in software. How to get it: not stated.
  What to do: If your Dell software uses BSAFE Crypto Module for Java, look for CMVP certificate 5361 and run it in approved mode; no mapping to Dell server or storage models is published.
  Vendor's wording: ML-DSA KeyGen, SigGen, SigVer; LMS SigVer
  Notes: FIPS 140-3 Level 1, active, initial validation June 30, 2026, sunset June 29, 2031; ML-KEM and SLH-DSA not listed. Second BSAFE Java certificate 5431 (July 21, 2026) lists no PQC algorithms. No CMVP certificate with PQC found for PowerEdge, iDRAC, PowerStore, PowerScale, PowerMax, Data Domain or PowerSwitch.
  [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5361)

## Planned or in preview

### PowerEdge servers

- **Firmware signing · LMS**. Models: PowerEdge (Dell does not name models). Announced (May 18, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: No PowerEdge model or firmware version is published for LMS-signed firmware; ask Dell which generations and BIOS/iDRAC versions carry it.
  **Claim check:** Says quantum-resistant firmware validation is being delivered to production PowerEdge starting in 2026 but names no models, versions or release notes, so it cannot be read as a shipped feature on any specific PowerEdge.
  Vendor's wording: LMS (NIST SP 800-208)
  Notes: Dell blog says platforms are adopting LMS for firmware signing and quantum-resistant firmware validation is being delivered to production PowerEdge platforms starting in 2026. No models, generations, BIOS or iDRAC versions, or release notes are named. Blog also mentions DC-SCM and TPM modules with PQC-aware key generation and attestation, again without models.
  [Source, vendor announcement](https://www.dell.com/en-us/blog/securing-storage-dell-s-layered-approach-to-pqc-readiness-is-the-pqc-blog2-one/)

### PowerEdge servers (iDRAC)

- **Root of trust**. Models: iDRAC (version not named by Dell). Announced (May 18, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: No iDRAC version is documented as PQC-verified; check your iDRAC release notes on Dell Support and ask Dell.
  **Claim check:** Says PQC-based verification 'at every link' of the iDRAC-to-BIOS chain with no algorithm, version or date; this is a direction, not a shipped feature.
  Notes: Dell blog says the firmware verification chain is evolving to support PQC-based verification at every link, from iDRAC firmware authentication to BIOS integrity validation. No algorithm, version or date given for iDRAC.
  [Source, vendor announcement](https://www.dell.com/en-us/blog/securing-storage-dell-s-layered-approach-to-pqc-readiness-is-the-pqc-blog2-one/)

### PowerStore

- **Other · ML-KEM-1024, ML-DSA-87**. Models: PowerStore Gen 3 (EDIF-capable Fibre Channel OCP cards, Emulex SecureHBA); Gen 3. Announced (October 27, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: software update.
  What to do: Check that your PowerStore is Gen 3 with EDIF-capable FC OCP cards and your hosts have SecureHBA adapters; the algorithm set is ML-KEM-1024 and ML-DSA-87.
  Vendor's wording: AES-GCM-256; ML-KEM-1024 key exchange; ML-DSA-87 signed certificates
  Notes: StorageReview (October 27, 2026) reports these algorithms (the CNSA 2.0 set, FC-SP-3) for the November PowerStore release, paired with supported PowerEdge servers; array adapters are 64G and 32G. Array decrypts in the adapter so dedupe and compression still work. Says Emulex adapters have shipped in PowerEdge since March 2025. Performance: article says traffic is decrypted in the array's adapter so dedupe and compression still work; no throughput figures.
  [Source, third party](https://www.storagereview.com/news/dell-powerstore-quantum-safe-fibre-channel-encryption-november-powerprotect-identity-recovery-ai-factory) · [Announcement](https://itwire.com/business-it-news/security/dell-technologies-strengthens-cybersecurity-and-resilience-across-ai-environments-identity-and-infrastructure)

### Dell software (cross-portfolio)

- **Firmware signing · ML-DSA**. Models: Dell software and code signing. Announced (May 18, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: No product or version is named for ML-DSA signing; ask Dell before assuming it for your software.
  **Claim check:** Says software and code signing is moving to ML-DSA with no products, versions or dates; this is a roadmap statement, not availability.
  Vendor's wording: ML-DSA (FIPS 204)
  Notes: Dell blog says software and code signing is moving to ML-DSA and cites OpenSSL 3.5 or later with PQC FIPS providers and BSAFE with ML-KEM and ML-DSA; no products, versions or dates are given.
  [Source, vendor announcement](https://www.dell.com/en-us/blog/securing-storage-dell-s-layered-approach-to-pqc-readiness-is-the-pqc-blog2-one/)

## Can't be upgraded

- **PowerEdge servers (Emulex SecureHBA) (Broadcom Emulex LPe38102 64G SecureHBA; 17G PowerEdge (tested platform); Factory 406-BBXT (full height), 540-BFRS (low profile); customer kit 406-BBXR (full height), 540-BFSL (low profile))**: Root of trust needs this hardware; installed older hardware will not get it. If your PowerEdge has an Emulex LPe38102 SecureHBA, Broadcom documents an LMS silicon root of trust; Dell publishes no minimum firmware version, so ask Dell or Broadcom. [Source, third party](https://www.nasdaq.com/press-release/broadcom-delivers-worlds-first-end-end-pqc-safe-flight-network-encryption-solution) · [KB or guide](https://docs.broadcom.com/doc/BC00-0428EN)
- **PowerEdge servers (Emulex SecureHBA) (Broadcom Emulex LPe38102 64G SecureHBA; 17G PowerEdge (tested platform); Factory 406-BBXT (full height), 540-BFRS (low profile); customer kit 406-BBXR (full height), 540-BFSL (low profile))**: Other needs this hardware; installed older hardware will not get it. Use an Emulex LPe38102 SecureHBA in the PowerEdge host and an EDIF-capable adapter or target port at the other end; no firmware-only path for hosts without a SecureHBA. [Source, third party](https://www.nasdaq.com/press-release/broadcom-delivers-worlds-first-end-end-pqc-safe-flight-network-encryption-solution) · [KB or guide](https://docs.broadcom.com/doc/BC00-0428EN)
- **PowerEdge servers (Emulex SecureHBA) (Emulex LPe37102 SecureHBA 32GFC dual-port (Dell-branded); 17G PowerEdge; Factory 406-BBXQ (full height), 406-BCBY (low profile); customer kit 406-BBXS (full height), 540-BFSM (low profile))**: Other needs this hardware; installed older hardware will not get it. For a 17G PowerEdge needing PQC in-flight Fibre Channel encryption at 32G, order the Emulex LPe37102 SecureHBA using the Dell part numbers listed. Claim check: The brief names ML-KEM-1024 only under SPDM endpoint authentication and lists AES-GCM-256 for in-flight encryption; the in-flight key negotiation algorithm is stated only in Broadcom's March 19, 2026 press release, for SecureHBAs generally. [Source, third party](https://docs.broadcom.com/doc/BC00-0428EN) · [KB or guide](https://docs.broadcom.com/doc/Emulex-SecureHBA-Fibre-Channel-Adapters-PB)
- **PowerStore (PowerStore systems and Fibre Channel cards other than PowerStore Gen 3 32/64 Gb FC network cards; not Gen 3)**: Not supported, per the vendor's own documentation. Newer hardware is needed. Needs PowerStore Gen 3 with 32/64 Gb FC network cards on PowerStoreOS 5.1; other arrays and cards are outside Dell's stated support. [Source, third party](https://www.wwt.com/article/partner-pov-powerstore-advances-pqc-readiness-with-end-to-end-encryption) · [Announcement](https://itwire.com/business-it-news/security/dell-technologies-strengthens-cybersecurity-and-resilience-across-ai-environments-identity-and-infrastructure)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Dell services

- **Crypto inventory**. Models: Dell Post-Quantum Readiness Assessment. Announced (October 27, 2026). How to get it: not stated.
  What to do: Ask Dell for the Post-Quantum Readiness Assessment to inventory cryptographic exposure.
  Notes: Dell announcement carried by iTWire (dateline October 27, 2026) says the assessment 'identifies cryptographic exposure across IT infrastructure and devices' and is available November 2026. I could not confirm it is now live. It is a service, not a product feature.
  [Source, third party](https://itwire.com/business-it-news/security/dell-technologies-strengthens-cybersecurity-and-resilience-across-ai-environments-identity-and-infrastructure)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **PowerEdge servers (iDRAC) (iDRAC10)**: Dell support article (last modified September 3, 2026) calls iDRAC10 AES-256 'quantum safe' and lists SHA-384/SHA-512 authentication. It does not mention PQC or LMS and lists no server models; Tolly report names Dell 17G PowerEdge with iDRAC 10. Claim check: Calls iDRAC10 AES-256 'quantum safe' without naming a key-exchange algorithm; AES-256 is a bulk cipher, so this does not make iDRAC10 post-quantum ready. [Source, vendor docs](https://www.dell.com/support/kbdoc/en-us/000348267)
- **PowerEdge servers (iDRAC) (iDRAC10)**: iDRAC10 version table (newest 1.30.31.10, June 26, 2026; 1.30.33.10 also listed) links release notes only as PDFs, which I did not read; the page text has no PQC, ML-KEM or LMS mention. [Source, vendor docs](https://www.dell.com/support/kbdoc/en-us/000305325/idrac10-versions-and-release-notes)
- **PowerStore (PowerStore (management plane))**: Dell blog says PQC-capable TLS, LDAP, MFA and SSO support is being delivered in phases with no products or dates named. Claim check: Says PQC-capable TLS, LDAP, MFA and SSO are being delivered in phases with no products or dates; this is a roadmap statement, not availability. [Source, vendor announcement](https://www.dell.com/en-us/blog/securing-storage-dell-s-layered-approach-to-pqc-readiness-is-the-pqc-blog2-one/)
- **PowerScale (PowerScale OneFS)**: OneFS 9.15 (released August 11, 2026) page lists OpenSSL support for FIPS 140-3 and has no quantum, PQC or ML-KEM mention. OneFS 9.14 and 9.15 release notes are behind a Dell login (not opened). PowerProtect snapshot integration for PowerScale is not a cryptography feature. [Source, vendor docs](https://www.dell.com/en-us/infohub/articles/powerscale-onefs-9-15-release)
- **PowerMax (PowerMax)**: No PowerMax statement found in Dell's PQC blogs or press coverage checked; the page cited is the Dell storage PQC blog, which makes no product-specific claim for PowerMax. [Source, vendor announcement](https://www.dell.com/en-us/blog/securing-storage-dell-s-layered-approach-to-pqc-readiness-is-the-pqc-blog2-one/)
- **PowerProtect Data Domain (Data Domain (DDOS))**: March 23, 2026 press coverage says Data Domain OS adds TLS 1.3 support and a DD3410 appliance; no PQC or key exchange group is stated. TLS 1.3 alone is not post-quantum. [Source, third party](https://securitybrief.co.uk/story/dell-adds-quantum-ready-cyber-protection-across-products)
- **PowerProtect Data Manager (PowerProtect Data Manager (PPDM))**: Press coverage (March 23, 2026) lists PPDM AI recovery assistant, anomaly detection and dashboard with no PQC claim. [Source, third party](https://securitybrief.co.uk/story/dell-adds-quantum-ready-cyber-protection-across-products)
- **PowerSwitch (PowerSwitch (OS10 and Enterprise SONiC))**: No PowerSwitch, OS10 or SONiC PQC statement found in Dell PQC blogs, press coverage or the sources above; Dell blogs mention networking only in a generic component list.
- **Dell software (OpenSSL FIPS provider) (Dell FIPS Module based on the OpenSSL FIPS Provider (CMVP certificate 5158))**: FIPS 140-3 Level 1 software module, active, initial validation February 13, 2026 with updates through October 21, 2026, sunset March 10, 2030; approved algorithm list shows none of ML-KEM, ML-DSA, SLH-DSA or LMS. A validation certificate that lists no PQC algorithm does not prove the product lacks PQC key exchange, so key exchange is unknown. Claim check: Dell's blog cites moving to OpenSSL 3.5 or later with PQC FIPS providers, but certificate 5158 lists no ML-KEM, ML-DSA, SLH-DSA or LMS, so PQC is not covered by this validation. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5158)
