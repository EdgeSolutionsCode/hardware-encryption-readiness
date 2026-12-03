# DigiCert

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Certificates.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/digicert.csv](../data/vendors/digicert.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### DigiCert Private CA (DigiCert ONE)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Private CA, ML-DSA certificate issuance; HSM-backed CA keys: Crypto4A, or Thales SafeNet Luna on firmware 7.9 or later; SoftHSM is evaluation/testing only. From Luna firmware 7.9. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: turn on a setting.
  What to do: Use Private CA with a Crypto4A or Luna 7.9+ HSM to issue ML-DSA certificates for internal PKI; do not rely on it for public web trust.
  **Claim check:** The May 28, 2026 blog says Private CA can issue ML-DSA certificates today, but production CA keys need a supported HSM, and DigiCert lists those HSMs as available in US data centers only.
  Notes: Private-trust certificates only. DigiCert says all three ML-DSA key types are supported and customer-hosted Private CA can create an MLDSA-65 root (release notes, March 5, 2026). Production CA keys need a PQC-capable HSM; DigiCert lists Crypto4A (described as a FIPS 140-validated module) and Thales Luna, and gives no FIPS statement for Luna. CRL checking works; OCSP does not yet (separate row). Key escrow for ML-DSA client keys works with Thales HSMs (August 5, 2026). DigiCert dates support for the final NIST version of ML-DSA to May 14, 2025.
  [Source, vendor docs](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html) · [Announcement](https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan)
- **Other · SLH-DSA**. Models: Private CA, SLH-DSA certificate issuance; Only SoftHSM (evaluation/testing only) is listed for SLH-DSA CA keys. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Test SLH-DSA CAs in Private CA, but plan production CA keys around ML-DSA until DigiCert lists an HSM for SLH-DSA.
  **Claim check:** Docs say all SLH-DSA key types are supported, but the only HSM listed for SLH-DSA CA keys is SoftHSM, which DigiCert labels evaluation/testing only.
  Vendor's wording: SLH-DSA (SLHDSA-128, SLHDSA-192, SLHDSA-256)
  Notes: Docs say all SLH-DSA key types are supported for private certificates. The release notes list recertification of CAs created from SLHDSA root templates (July 16, 2025) and support for the finalized SLH-DSA standard (November 5, 2026). The planning page lists no hardware HSM for SLH-DSA CA keys.
  [Source, vendor docs](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/get-started/trust-architecture-playbook/issuance-pillar/planning-for-post-quantum-cryptography.html)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: Private CA, ML-KEM certificate issuance. From Release notes entry dated September 2, 2026. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Use Private CA to issue ML-KEM certificates to applications that already support KEM-based authentication.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (X.509 certificates per RFC 9935)
  Notes: Private CA signs certificates that carry ML-KEM public keys when the CSR contains one. This is certificate issuance for KEM keys; it does not itself change how a device negotiates a session. DigiCert's platform table marks ML-KEM supported for Private CA, TrustCore SDK and TrustEdge, and not for Trust Lifecycle Manager, Device Trust or Software Trust.
  [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/ca-manager.html) · [KB or guide](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html)

### DigiCert Trust Lifecycle Manager

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Trust Lifecycle Manager, ML-DSA certificate profiles. From Needs a private issuing CA in DigiCert Private CA. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Create a certificate profile with an ML-DSA key type backed by a PQC-ready Private CA issuing CA, then enroll devices and users.
  Notes: Private certificates only. Enrollment by CSR, EST, REST API or admin web request; cloud key escrow for ML-DSA is available on the generic user and private S/MIME templates. Revoke, suspend/resume and escrow/recover work on PQC certificates. Example CSRs need OpenSSL 3.5.0 or later. The pages carry no release date.
  [Source, vendor docs](https://docs.digicert.com/en/trust-lifecycle-manager/post-quantum-cryptography-pqc.html) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/post-quantum-cryptography-pqc/issue-pqc-dilithium-certificates.html)
- **Other · SLH-DSA**. Models: Trust Lifecycle Manager, SLH-DSA certificate profiles. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Use Admin web request with a PQC-ready issuing CA to get SLH-DSA certificates; confirm your endpoint agent supports the key type.
  Notes: The July 2, 2026 release note adds ML-DSA and SLH-DSA to agent-delivered Admin web request with Private CA. The Trust Lifecycle Manager PQC page says certificates can use ML-DSA or SLH-DSA. SLH-DSA key types are not supported for issuance and renewal in DigiCert Trust Assistant 1.3.3 (separate row).
  [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/trust-lifecycle-manager-release-notes.html) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/post-quantum-cryptography-pqc.html)
- **Other · ML-DSA, SLH-DSA**. Models: DigiCert Trust Assistant (Software KeyStore). From Trust Assistant 1.3.3. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade DigiCert Trust Assistant to 1.3.3 or later to use ML-DSA with the software keystore.
  **Claim check:** The release note headline lists ML-DSA and SLH-DSA support, but SLH-DSA cannot be used to issue or renew certificates in this release.
  Vendor's wording: ML-DSA, SLH-DSA (key generation and import; SLH-DSA not usable for issuance or renewal in this release)
  Notes: Release note August 7, 2026: PQC support for the DigiCert Software KeyStore. DigiCert states SLH-DSA key types are not supported in certificate issuance and renewal workflows in this release.
  [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/trust-lifecycle-manager-release-notes.html)
- **Other · ML-DSA**. Models: DigiCert Trust Assistant (Windows keystore), Windows 11; Windows 11. From Trust Assistant 1.3.5. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: On Windows 11 endpoints, upgrade DigiCert Trust Assistant to 1.3.5 or later to issue and renew ML-DSA certificates into the Windows keystore.
  Notes: Release note October 1, 2026: PQC support for the Windows operating system keystore, covering CSR generation, signing, and certificate import/export.
  [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/trust-lifecycle-manager-release-notes.html)

### DigiCert Software Trust Manager (code signing)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Software Trust Manager, ML-DSA code-signing keypairs; PQC-enabled HSM in US data centers. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: turn on a setting.
  What to do: Enable PQC algorithms in your Software Trust Manager account, create an MLDSA keypair, and generate the certificate with a PQC certificate profile.
  Notes: Admins enable PQC algorithms under account settings (needs Manage account settings permission or the Lead role); users then create PQC keypairs and certificates with an SMCTL or UI flow. The docs call these private PQC keypairs and do not say whether the resulting code-signing certificates chain to a public root. The platform support page lists sign and verify-hash commands with PQC algorithms for Software Trust. The public release notes show no PQC entry, and DigiCert gives no start date.
  [Source, vendor docs](https://docs.digicert.com/en/software-trust-manager/get-started/overview/post-quantum-cryptography/enable-pqc-algorithms-for-keypairs.html) · [KB or guide](https://docs.digicert.com/en/software-trust-manager/get-started/overview/post-quantum-cryptography/generate-a-certificate-using-a-pqc-keypair.html)
- **Other · SLH-DSA**. Models: Software Trust Manager, SLH-DSA code-signing keypairs; PQC-enabled HSM in US data centers. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: turn on a setting.
  What to do: Use SLH-DSA keypairs only for long-lived signing keys after confirming your account is on a US data center.
  Vendor's wording: SLH-DSA (12 variants: SHA2 or SHAKE at 128, 192 and 256 bits, s and f)
  Notes: The keypair page lists SLH-DSA variants. The platform support table marks Software Trust as supporting SLH-DSA with a footnote that SLH-DSA needs the PQC-enabled HSM, available in US data centers only.
  [Source, vendor docs](https://docs.digicert.com/en/software-trust-manager/get-started/overview/post-quantum-cryptography/enable-pqc-algorithms-for-keypairs.html) · [KB or guide](https://docs.digicert.com/en/software-trust-manager/get-started/overview/post-quantum-cryptography/generate-a-certificate-using-a-pqc-keypair.html)

### DigiCert Device Trust Manager

- **Other · ML-DSA-44**. Models: Device Trust Manager, pure ML-DSA certificates. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update the device crypto stack (for example TrustCore SDK), generate an ML-DSA keypair and CSR, and enroll through Device Trust Manager.
  Vendor's wording: ML-DSA (ML-DSA-44 server-side key generation fixed August 11, 2026)
  Notes: Page says Device Trust Manager is PQC ready: pure ML-DSA issuance and renewal over EST, SCEP, ACME, CMPv2 and REST API, batch issuance, and client-side or server-side key generation. PQC over TLS needs TLS 1.3. The October 1, 2026 release adds PQC-safe and PQC-vulnerable certificate and device counts. Device-side support depends on the device crypto library.
  [Source, vendor docs](https://docs.digicert.com/en/device-trust-manager/get-started/overview/post-quantum-readiness-for-iot.html) · [Announcement](https://www.digicert.com/blog/the-ga-release-of-device-trust-manager) · [KB or guide](https://docs.digicert.com/en/whats-new/release-notes/device-trust-manager.html)
- **Other · ML-DSA**. Models: Device Trust Manager, composite certificates. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Confirm with DigiCert that your device certificate template can issue composite certificates before designing around them.
  **Claim check:** The readiness page says composite certificates are supported, but the Device Trust Manager release note of May 14, 2025 says composite algorithms are not supported in certificate templates; the two DigiCert pages disagree.
  Vendor's wording: Composite (pairs ML-DSA with a classical algorithm)
  Notes: The readiness page lists composite certificate issuance and renewal over EST, SCEP, ACME, CMPv2 and REST API. The May 14, 2025 release note says Falcon and composite algorithms are not supported in certificate templates, and the planning page says hybrid PQC certificates are not issued.
  [Source, vendor docs](https://docs.digicert.com/en/device-trust-manager/get-started/overview/post-quantum-readiness-for-iot.html) · [KB or guide](https://docs.digicert.com/en/whats-new/release-notes/device-trust-manager.html)

### DigiCert TrustCore SDK and TrustEdge

- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87, SLH-DSA**. Models: TrustCore SDK (open source, AGPL v3 or commercial). Opt-in: has to be turned on. Waiting on FIPS validation. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Build device firmware against the TrustCore SDK with ML-KEM and ML-DSA enabled and check the TLS 1.3 handshake offers an ML-KEM group.
  **Claim check:** The SDK page says it is quantum ready for ML-KEM TLS 1.3. It does not state which key-exchange group the handshake uses.
  Vendor's wording: ML-KEM-512/768/1024, ML-DSA-44/65/87, SLH-DSA; TLS 1.3 via NanoSSL
  Notes: DigiCert lists ML-KEM, ML-DSA and SLH-DSA in the SDK and says NanoSSL has PQC-ready handshake options without saying whether the key exchange is hybrid. The SDK page says it supports FIPS 140-2 and 140-3 Level 1 certification options, not a completed validation. ML-KEM public keys are up to 1568 bytes and private keys up to 3168 bytes. No performance figures are published.
  [Source, vendor docs](https://dev.digicert.com/en/trustcore-sdk/crypto-interface/post-quantum-cryptographic-algorithms.html) · [KB or guide](https://dev.digicert.com/trustcore-sdk/compliance-and-regulations/post-quantum-cryptography-support-in-trustcore-sdk.html)
- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: TrustEdge (device agent). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use TrustEdge on devices to create ML-DSA keypairs and CSRs for Device Trust Manager.
  Vendor's wording: ML-KEM, ML-DSA, SLH-DSA (platform table); generates ML-DSA keypairs and CSRs
  Notes: The platform support table marks TrustEdge as supporting ML-DSA, SLH-DSA and ML-KEM. The readiness page names TrustEdge for generating ML-DSA keypairs and CSRs on devices. No separate TrustEdge PQC page was found.
  [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [KB or guide](https://docs.digicert.com/en/device-trust-manager/get-started/overview/post-quantum-readiness-for-iot.html)

### DigiCert hosted services

- **TLS · X25519MLKEM768**. Models: DigiCert public service endpoints. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: Make sure clients that call DigiCert APIs use TLS 1.3 libraries that offer X25519MLKEM768 (OpenSSL 3.5 or later).
  **Observed, answered by another provider:** one.digicert.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 9:56 PM UTC, answered by Imperva (CNAME sjmqo3x.impervadns.net, an Imperva Cloud WAF name). Answered by Imperva, not by DigiCert. It shows Imperva's key exchange for this host and says nothing about DigiCert's own servers.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange)
  Notes: DigiCert's blog says: "Major public-facing DigiCert TLS endpoints, including www.digicert.com and one.digicert.com, already support x25519mlkem768 key exchange." Its Phase 1 plan is to "Get every TLS connection across DigiCert infrastructure to support TLS 1.3 with x25519mlkem768 key exchange." DigiCert also states internal authentication will move to ML-DSA-44 and targets completing its core migration by 2029.
  [Source, vendor announcement](https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan)

## Planned or in preview

### DigiCert Private CA (DigiCert ONE)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87, composite-ML-DSA**. Models: Private CA, composite and hybrid certificates. Announced (August 11, 2026). FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: none announced.
  What to do: Use pure ML-DSA now; ask DigiCert before committing to composite certificates because no release date is public.
  Vendor's wording: Composite ML-DSA (MLDSA44-Ed25519, MLDSA44-RSA2048-PSS, MLDSA65-Ed25519, MLDSA87-Ed448)
  Notes: The planning page says DigiCert does not currently support issuance of hybrid PQC certificates and is monitoring the IETF Composite work. The August 11, 2026 blog says DigiCert plans to support four of the 18 composite standards at a later date and gives no date. The May 28, 2026 blog says DigiCert will support customers who need hybrid during migration periods. DigiCert recommends pure ML-DSA unless regulation requires composites.
  [Source, vendor docs](https://www.digicert.com/blog/how-composite-signatures-fit-into-pqc-migration) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/get-started/trust-architecture-playbook/issuance-pillar/planning-for-post-quantum-cryptography.html)

### DigiCert CertCentral (public trust)

- **TLS · ML-DSA**. Models: CertCentral public TLS/SSL certificates. Announced (May 28, 2026). FIPS behavior not stated. PQC only, no classical algorithm. How to get it: none announced.
  What to do: Keep public TLS on RSA or ECDSA and enable hybrid ML-KEM key exchange on your servers; do not wait for public ML-DSA certificates.
  Vendor's wording: ML-DSA (planned)
  Notes: DigiCert says CertCentral does not currently issue public CA certificates with PQC algorithms and PQC is not supported through DigiCert public CAs. The May 28, 2026 blog says public PQC certificates depend on CA/B Forum and browser acceptance and DigiCert plans to offer public ML-DSA as soon as standards permit. No date.
  [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [Announcement](https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan) · [KB or guide](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html)
- **Other · ML-DSA**. Models: CertCentral public S/MIME and public code-signing certificates. Announced (May 28, 2026). FIPS behavior not stated. PQC only, no classical algorithm. How to get it: none announced.
  What to do: Use Private CA or Software Trust Manager for PQC S/MIME or code signing inside your own trust domain; public ones are not available.
  Vendor's wording: ML-DSA (planned)
  Notes: DigiCert's statements cover public CA certificates in general and name no separate S/MIME or code-signing timeline.
  [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [Announcement](https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan) · [KB or guide](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html)
- **TLS**. Models: Merkle Tree Certificates (public web PKI alternative). Announced (May 28, 2026). FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: No action now; watch for browser and CA/B Forum decisions on MTC.
  Vendor's wording: Merkle Tree Certificates
  Notes: DigiCert says it is developing MTC prototypes and intends to support MTC issuance alongside traditional public CA services. No date.
  [Source, vendor docs](https://www.digicert.com/blog/digicert-post-quantum-infrastructure-migration-plan)

### DigiCert PQC Labs

- **Other · ML-DSA-44, FN-DSA, SLH-DSA, Falcon**. Models: DigiCert Labs PQC certificate playground. Preview. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: none announced.
  What to do: Use PQC Labs to test PQC certificate chains and client compatibility, never to protect production.
  Vendor's wording: Composite (MLDSA44-Ed25519 suggested), CROSS (code-based), Falcon (FN-DSA-512 suggested), ML-DSA-44, SLH-DSA-SHA2-128s
  Notes: DigiCert calls it a beta service for evaluation and testing only, and says certificates it issues are not for production use. The page does not mention ML-KEM.
  [Source, vendor docs](https://www.digicert.com/digicert-labs)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### DigiCert Trust Lifecycle Manager

- **Crypto inventory**. Models: Trust Lifecycle Manager, PQC certificate discovery. How to get it: turn on a setting.
  What to do: Run the enhanced system scan to inventory certificates and see which are PQC.
  Vendor's wording: Discovers existing PQC certificates by network scan
  Notes: Release note August 7, 2026 (Enhanced system scan): discovery of post-quantum certificates. The TLM PQC page says network scans find existing PQC certificates. No CBOM output is documented in these release notes.
  [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/trust-lifecycle-manager-release-notes.html) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/post-quantum-cryptography-pqc.html)

### DigiCert Quantum Central

- **Crypto inventory**. Models: Quantum Central (DigiCert ONE). How to get it: none announced.
  What to do: Use Quantum Central to inventory certificates and keys and export a CBOM to track what still uses RSA or ECC.
  Vendor's wording: n/a (inventory); exports CBOMs
  Notes: Preview started July 1, 2026; general availability September 24, 2026. Imports from DigiCert ONE (starting with Trust Lifecycle Manager), network scans, xBOM uploads, Azure Key Vault, AWS KMS and Google Cloud KMS (metadata only), and CyberArk, Keyfactor and CSV certificate imports (no private keys). Policies can set post-quantum readiness standards and tracking syncs with Jira.
  [Source, vendor announcement](https://docs.digicert.com/en/quantum-central/quantum-central-release-notes.html) · [Announcement](https://www.digicert.com/news/digicert-quantum-central-now-available-to-help-organizations-turn-pqc-plans-into-action) · [KB or guide](https://docs.digicert.com/en/quantum-central.html)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **DigiCert Private CA (DigiCert ONE) (Private CA, Falcon (FN-DSA))**: DigiCert says Private CA does not currently support Falcon and points customers to DigiCert PQC Labs for testing. Release notes (May 14, 2025) say Composite and Falcon algorithms are hidden in CA Manager. Recorded as none-found because DigiCert does not say it will never add Falcon. [Source, vendor docs](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html) · [KB or guide](https://docs.digicert.com/en/whats-new/release-notes/ca-manager.html)
- **DigiCert Private CA (DigiCert ONE) (Private CA, OCSP for PQC certificates)**: DigiCert says ML-DSA and SLH-DSA certificates fully support CRL checking but do not yet support OCSP. The platform page adds that OCSP for ML-DSA is not defined in an RFC yet. Recorded as none-found because DigiCert does not say OCSP will never come. [Source, vendor docs](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html) · [KB or guide](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html)
- **DigiCert Private CA (DigiCert ONE) (Private CA, LMS and XMSS stateful hash-based signatures)**: The planning page describes LMS and XMSS as suited to firmware signing but names no DigiCert product that issues them and says LMS is not recommended for general-purpose PKI or WebPKI. [Source, vendor docs](https://docs.digicert.com/en/trust-lifecycle-manager/get-started/trust-architecture-playbook/issuance-pillar/planning-for-post-quantum-cryptography.html)
- **DigiCert Private CA (DigiCert ONE) (Private CA with Thales SafeNet Luna HSM below firmware 7.9; Thales SafeNet Luna HSM)**: Older release: the gear can update in place to a release with PQC. Release note (May 20, 2026): PQC algorithms are available only on Thales HSMs running firmware 7.9 or later. The February 12, 2026 entry says ML-DSA with Thales HSM requires 7.9.0 or later. [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/ca-manager.html) · [KB or guide](https://docs.digicert.com/en/digicert-private-ca/use-post-quantum-cryptography.html)
- **DigiCert Private CA (DigiCert ONE) (Private CA in non-US DigiCert ONE data centers (HSM-backed PQC); Non-US DigiCert ONE regions)**: The vendor says the PQC-enabled HSM is available in United States data centers only. DigiCert states the PQC-enabled HSM is available in United States data centers only. SoftHSM, which is evaluation/testing only, is the option listed for all regions. No date is given for other regions. [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [KB or guide](https://docs.digicert.com/en/trust-lifecycle-manager/get-started/trust-architecture-playbook/issuance-pillar/planning-for-post-quantum-cryptography.html)
- **DigiCert Trust Lifecycle Manager (DigiCert Trust Assistant on Windows 10 and earlier Windows; Windows 10 and earlier)**: The vendor says ML-DSA certificate support in Trust Assistant is available only on Windows 11. Release note October 1, 2026: PQC support for ML-DSA certificates is available only on Windows 11. [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/trust-lifecycle-manager-release-notes.html)
- **DigiCert Software Trust Manager (code signing) (Software Trust Manager in non-US data centers; Non-US DigiCert data centers)**: The vendor says the PQC-enabled HSM is available in United States data centers only. DigiCert states the PQC-enabled HSM is available in United States data centers only. No date is given for other regions. [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [KB or guide](https://docs.digicert.com/en/software-trust-manager/get-started/overview/post-quantum-cryptography/enable-pqc-algorithms-for-keypairs.html)
- **DigiCert KeyLocker (KeyLocker (cloud code-signing key storage))**: The KeyLocker overview describes FIPS 140-2 level 3 private key storage for code-signing certificates and does not mention PQC. DigiCert documents PQC code signing under Software Trust Manager, not KeyLocker. [Source, vendor docs](https://docs.digicert.com/en/digicert-keylocker.html)
- **DigiCert Device Trust Manager (Device Trust Manager, SLH-DSA and Falcon (FN-DSA))**: The April 10, 2025 release note adds SLH-DSA and FN-DSA. The May 14, 2025 note then says FN-DSA (Falcon) and composite algorithms are currently not supported in certificate templates. The platform support table marks Device Trust as supporting SLH-DSA. The readiness page does not mention SLH-DSA or FN-DSA for the product. Claim check: The release notes of April 10, 2025 and May 14, 2025 conflict on FN-DSA, and the product pages do not settle it. [Source, vendor docs](https://docs.digicert.com/en/whats-new/release-notes/device-trust-manager.html) · [KB or guide](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html)
- **DigiCert Document Trust (Content Trust Manager) (Document Trust)**: DigiCert's PQC support table shows no support for ML-DSA, SLH-DSA or ML-KEM on Document Trust. The marketing page describes safeguarding long-lived signatures but does not state PQC signing. [Source, vendor docs](https://docs.digicert.com/en/platform-overview/digicert-solutions-for-post-quantum-computing.html) · [KB or guide](https://www.digicert.com/pqc)
