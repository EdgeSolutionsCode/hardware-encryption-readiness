# Everpure (formerly Pure Storage)

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Storage.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/everpure.csv](../data/vendors/everpure.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### FlashArray

- **Other · ML-KEM-1024, ML-DSA-87**. Models: FlashArray//XL130 R5 with Emulex SecureHBA (LPe38102, LPe37102); R5; adapters Emulex LPe38102 (64GFC) and LPe37102 (32GFC). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: On a Fibre Channel FlashArray//XL130 R5 ordered with Emulex SecureHBA, use Emulex LPe38102 or LPe37102 SecureHBAs on both the array and the host servers so encryption can be negotiated at FC login; ask Everpure for the required Purity//FA version and for other FlashArray models, which are not stated publicly.
  **Claim check:** StorageReview's Broadcom-sponsored review says only "PQC-safe" and names no algorithm. Broadcom's March 19, 2026 release (the syndicated copy linked here) names ML-KEM-1024 and lists ML-DSA-87 under key negotiation.
  Vendor's wording: AES-GCM-256 data encryption; key negotiation with ML-KEM-1024 and ML-DSA-87; FC-SP-3 session keys
  Notes: Fibre Channel in-flight encryption done in the Broadcom Emulex SecureHBA, not in Purity. Syndicated Broadcom press release quotes an Everpure VP; no Everpure-authored page was found. Purity version, other FlashArray models, and FIPS status not stated. Encryption is negotiated at FC login when both ends support it; whether it is on by default is not stated. StorageReview review (Broadcom-sponsored, March 19, 2026) says XL130 R5 with SecureHBA is shipping and future models will offer SecureHBA as a standard FC adapter option; it names no algorithms. Tested on one model only. The Broadcom page is linked through an AOL syndication copy. Vendor-stated implementation: encryption is fully offloaded to the adapter hardware. Only published performance figure: the sponsored review reports no measurable performance penalty and no CPU overhead on host or array, from one XL130 R5 test; no throughput numbers are given.
  [Source, third party](https://lite.aol.com/tech/story/0022/20260319/9674757.htm)
- **Root of trust · ML-KEM-1024, ML-DSA-87, LMS**. Models: FlashArray//XL130 R5 with Emulex SecureHBA (LPe38102, LPe37102); R5; Emulex SecureHBA LPe38100/LPe37100 series. Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in hardware. How to get it: not stated.
  What to do: Check that the hosts and the array both use Emulex SecureHBA (LPe38102 or LPe37102) to get the adapter's post-quantum firmware authentication; no public statement covers Purity firmware signing, so ask Everpure about that.
  Vendor's wording: LMS-based silicon root of trust for adapter firmware authentication; SPDM 1.4 endpoint authentication with ML-DSA-87 and ML-KEM-1024
  Notes: Applies to the Broadcom HBA inside the array, per the Broadcom press release. Says nothing about Purity or array firmware signing or secure boot. Broadcom product brief (https://docs.broadcom.com/doc/Emulex-SecureHBA-Fibre-Channel-Adapters-PB) describes PQC silicon root of trust and SPDM but names no algorithms. Implementation is silicon (hardware root of trust) per the Broadcom release.
  [Source, third party](https://lite.aol.com/tech/story/0022/20260319/9674757.htm)

## Planned or in preview

### Evergreen / Purity (FlashArray, FlashBlade)

- **Other**. Models: Platform-wide. Announced (March 3, 2025). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: none announced.
  What to do: No dated Everpure commitment exists; ask Everpure whether and when Evergreen subscriptions will include PQC updates.
  **Claim check:** StorageReview's article (March 3, 2025) says Pure Storage is working on integrating post-quantum security into its Evergreen architecture. It names no algorithm, version or date and cites no Everpure source.
  Notes: Third-party StorageReview article (March 3, 2025) says Pure Storage is working on integrating post-quantum security into its Evergreen architecture. No Everpure source, timeline, or algorithms. The announced date is the article date, not the date of Everpure's statement.
  [Source, third party](https://www.storagereview.com/review/q-day-is-coming-is-your-storage-quantum-safe)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **FlashArray (Purity Encryption Module (Purity//FA, module version FA-2.0))**: Data at rest uses always-on AES-256. CMVP certificate 4937 (FIPS 140-3, Level 1, validated 2025-01-06) lists AES-CTR, AES-ECB, AES-KW, Counter DRBG, HMAC-SHA2-256, SHA2-256 and no ML-KEM or ML-DSA. CAVP entry for Purity module FA-2.0 (first validated 2025-11-05, https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/details?product=20450) also lists no PQC algorithms. AES-256 is symmetric; no PQC change needed for the cipher itself. Everpure trust center says the encryption is applied at the firmware level and is not dependent on hardware; treated as software. No key exchange is involved in data at rest. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4937)
- **FlashBlade (FlashBlade Data Encryption Module (Purity//FB))**: Data at rest uses always-on AES-256. CMVP certificate 5000 (FIPS 140-3, Level 1, validated 2025-04-17, marked interim validation) lists AES-XTS only; no ML-KEM or ML-DSA. Everpure trust center says the encryption is applied at the firmware level and is not dependent on hardware; treated as software. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5000)
- **FlashArray (Purity//FA (management and data-protocol TLS))**: Everpure Security and Compliance Assurance Packet (September 2026) says transmission requires TLS 1.2 or above and mentions no post-quantum key exchange. Purity release notes and admin guides are behind the Pure1/support login. [Source, vendor docs](https://www.everpuredata.com/content/dam/pdf/en/white-papers/wp-security-compliance-assurance-packet.pdf)
- **FlashArray (Purity//FA (SSH administration))**: No public statement on post-quantum SSH key exchange or host keys was found. The Security and Compliance Assurance Packet has no SSH algorithm detail. [Source, vendor docs](https://www.everpuredata.com/content/dam/pdf/en/white-papers/wp-security-compliance-assurance-packet.pdf)
- **FlashBlade (Purity//FB (management and S3/NFS/SMB protocol TLS))**: Same packet: TLS 1.2 or above, S3/NFS/SMB protocol encryption available, no post-quantum mention. FlashBlade is Ethernet; the Emulex FC SecureHBA does not apply. [Source, vendor docs](https://www.everpuredata.com/content/dam/pdf/en/white-papers/wp-security-compliance-assurance-packet.pdf)
- **FlashBlade (Purity//FB (SSH administration))**: Everpure's trust center has no post-quantum or SSH algorithm statement. [Source, vendor docs](https://www.everpuredata.com/trust-center.html)
- **FlashArray and FlashBlade (Replication and SafeMode)**: Packet says replication encryption is available but gives no algorithms and no post-quantum mention. SafeMode snapshots are not a transport feature; nothing PQC-related found. [Source, vendor docs](https://www.everpuredata.com/content/dam/pdf/en/white-papers/wp-security-compliance-assurance-packet.pdf)
- **Pure1 and Fusion (Pure1 cloud management; Fusion)**: Trust center and home page have no post-quantum statement. Packet says TLS 1.2 or above. March 2026 Everpure launch blog (https://blog.everpuredata.com/products/everpure-launch-blog-march-2026-edition/) has no quantum mention. [Source, vendor docs](https://www.everpuredata.com/trust-center.html)
- **Portworx (Portworx Enterprise)**: No public Portworx statement on post-quantum cryptography was found.
- **FlashArray and FlashBlade (Platform-wide)**: Only evidence is a job listing (third-party aggregator copy, posted November 1, 2026) for a Quantum Security engineering manager to prepare FlashArray and FlashBlade for the post-quantum era, starting with an audit of non-quantum-safe algorithms and a remediation roadmap. Shows internal effort; no customer feature or date. Not an Everpure-hosted page. [Source, third party](https://freehire.me/jobs/engineering-manager-quantum-security-pure-storage-ifxrpsns)
