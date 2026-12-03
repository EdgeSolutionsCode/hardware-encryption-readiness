# Google Cloud

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Cloud, Key management. Scope: Google Cloud services, including Cloud KMS, load balancers and Cloud VPN.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/google-cloud.csv](../data/vendors/google-cloud.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Cloud KMS

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: ML-DSA signing keys (software protection level). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Create a software-protected ML-DSA key in Cloud KMS for signing that must outlive classical RSA/ECDSA; do not plan on HSM-protected ML-DSA yet.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204), pure and external-mu variants (PQ\_SIGN\_ML\_DSA\_\*)
  Notes: Release notes list the signing algorithms as General Availability on July 16, 2026 (preview began February 21, 2025 with ML-DSA-65 only). The algorithms page lists them for the software protection level only; the HSM, single-tenant HSM and EKM tables for these algorithms are empty. Standalone only: Cloud KMS does not offer hybrid classical plus PQC signatures. KMS does not verify signatures; the customer verifies with openly available SDKs. Google does not state regions on these pages. Docs cite FIPS 204 as the standard but say nothing about FIPS 140 validation for these keys.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/release-notes) · [Announcement](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms) · [KB or guide](https://docs.cloud.google.com/kms/docs/algorithms)
- **Other · SLH-DSA**. Models: SLH-DSA signing keys (software protection level). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Use SLH-DSA-SHA2-128s in Cloud KMS where you want a signature that does not depend on lattice assumptions, accepting larger signatures and software-only keys.
  Vendor's wording: SLH-DSA-SHA2-128s (FIPS 205), pure and pre-hash SHA-256 variant (PQ\_SIGN\_SLH\_DSA\_SHA2\_128S, PQ\_SIGN\_HASH\_SLH\_DSA\_SHA2\_128S\_SHA256)
  Notes: General Availability per the July 16, 2026 release note (preview began February 21, 2025). Only the 128s parameter set at NIST Level 1 is offered. Software protection level only. Stateless hash-based, so it does not rest on lattice math; Google describes it as defense in depth. No hybrid mode.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/release-notes) · [Announcement](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms) · [KB or guide](https://docs.cloud.google.com/kms/docs/digital-signatures)
- **Other · ML-KEM-768, ML-KEM-1024**. Models: ML-KEM key encapsulation keys (software protection level). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Use ML-KEM-1024 keys if you need CNSA 2.0 alignment, or X-Wing for general use, and do the encapsulation client-side with a supported library.
  Vendor's wording: ML-KEM-768, ML-KEM-1024 (FIPS 203), purpose KEY\_ENCAPSULATION
  Notes: Google's July 28, 2026 blog and August 11, 2026 roadmap say ML-KEM in Cloud KMS is generally available. The Cloud KMS release notes only show the September 23, 2025 preview entry and no later KEM entry, and the KEM docs page carries no preview or GA label, so the GA date for ML-KEM could not be confirmed in the release notes. KMS generates keys and decapsulates; it does not encapsulate (the caller does that with the public key). Software protection level only per the algorithms page.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/key-encapsulation-mechanisms) · [Announcement](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms)

### Cloud Load Balancing

- **TLS · X25519MLKEM768**. Models: Global external Application Load Balancer. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test your clients now, then either leave the default on or set the SSL policy to DEFERRED until October 2027; ensure inspection devices in front of the load balancer pass the larger handshake.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange), TLS 1.3
  Notes: Global external Application Load Balancer. On by default since October 2026 (hybrid X25519MLKEM768 offered to clients that advertise it with TLS 1.3); initial availability announced June 2, 2026 as opt-in. Set post-quantum-key-exchange to DEFERRED in an SSL policy to delay it until October 2027; after October 2027 it is always on. Release notes dated November 16, 2026 describe Phase 2 as having started then, while the docs page says since October 2026. Frontend (client to load balancer) only. FIPS\_202205 policy: X25519MLKEM768 is also allowed when enabled. Clients without TLS 1.3 or X25519MLKEM768 are unaffected; the June 2026 forum post warns that buggy clients and middleboxes may fail on the larger ClientHello. Regions are not stated. Release notes: https://docs.cloud.google.com/load-balancing/docs/release-notes
  [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls) · [Announcement](https://discuss.google.dev/t/announcing-quantum-safe-key-exchange-for-application-network-proxy-load-balancers/368669) · [KB or guide](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)
- **TLS · X25519MLKEM768**. Models: Classic Application Load Balancer. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test your clients now, then either leave the default on or set the SSL policy to DEFERRED until October 2027; ensure inspection devices in front of the load balancer pass the larger handshake.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange), TLS 1.3
  Notes: Classic Application Load Balancer. On by default since October 2026 (hybrid X25519MLKEM768 offered to clients that advertise it with TLS 1.3); initial availability announced June 2, 2026 as opt-in. Set post-quantum-key-exchange to DEFERRED in an SSL policy to delay it until October 2027; after October 2027 it is always on. Release notes dated November 16, 2026 describe Phase 2 as having started then, while the docs page says since October 2026. Frontend (client to load balancer) only. FIPS\_202205 policy: X25519MLKEM768 is also allowed when enabled. Clients without TLS 1.3 or X25519MLKEM768 are unaffected; the June 2026 forum post warns that buggy clients and middleboxes may fail on the larger ClientHello. Regions are not stated.
  [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls) · [Announcement](https://discuss.google.dev/t/announcing-quantum-safe-key-exchange-for-application-network-proxy-load-balancers/368669) · [KB or guide](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)
- **TLS · X25519MLKEM768**. Models: Regional external Application Load Balancer. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test your clients now, then either leave the default on or set the SSL policy to DEFERRED until October 2027; ensure inspection devices in front of the load balancer pass the larger handshake.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange), TLS 1.3
  Notes: Regional external Application Load Balancer. On by default since October 2026 (hybrid X25519MLKEM768 offered to clients that advertise it with TLS 1.3); initial availability announced June 2, 2026 as opt-in. Set post-quantum-key-exchange to DEFERRED in an SSL policy to delay it until October 2027; after October 2027 it is always on. Release notes dated November 16, 2026 describe Phase 2 as having started then, while the docs page says since October 2026. Frontend (client to load balancer) only. FIPS\_202205 policy: X25519MLKEM768 is also allowed when enabled. Clients without TLS 1.3 or X25519MLKEM768 are unaffected; the June 2026 forum post warns that buggy clients and middleboxes may fail on the larger ClientHello. Regions are not stated.
  [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls) · [Announcement](https://discuss.google.dev/t/announcing-quantum-safe-key-exchange-for-application-network-proxy-load-balancers/368669) · [KB or guide](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)
- **TLS · X25519MLKEM768**. Models: Cross-region internal and regional internal Application Load Balancers. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test your clients now, then either leave the default on or set the SSL policy to DEFERRED until October 2027; ensure inspection devices in front of the load balancer pass the larger handshake.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange), TLS 1.3
  Notes: Cross-region internal and regional internal Application Load Balancers. On by default since October 2026 (hybrid X25519MLKEM768 offered to clients that advertise it with TLS 1.3); initial availability announced June 2, 2026 as opt-in. Set post-quantum-key-exchange to DEFERRED in an SSL policy to delay it until October 2027; after October 2027 it is always on. Release notes dated November 16, 2026 describe Phase 2 as having started then, while the docs page says since October 2026. Frontend (client to load balancer) only. FIPS\_202205 policy: X25519MLKEM768 is also allowed when enabled. Clients without TLS 1.3 or X25519MLKEM768 are unaffected; the June 2026 forum post warns that buggy clients and middleboxes may fail on the larger ClientHello. Regions are not stated.
  [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls) · [Announcement](https://discuss.google.dev/t/announcing-quantum-safe-key-exchange-for-application-network-proxy-load-balancers/368669) · [KB or guide](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)
- **TLS · X25519MLKEM768**. Models: Global external proxy Network Load Balancer and classic proxy Network Load Balancer. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test your clients now, then either leave the default on or set the SSL policy to DEFERRED until October 2027; ensure inspection devices in front of the load balancer pass the larger handshake.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange), TLS 1.3
  Notes: Global external proxy Network Load Balancer and classic proxy Network Load Balancer. On by default since October 2026 (hybrid X25519MLKEM768 offered to clients that advertise it with TLS 1.3); initial availability announced June 2, 2026 as opt-in. Set post-quantum-key-exchange to DEFERRED in an SSL policy to delay it until October 2027; after October 2027 it is always on. Release notes dated November 16, 2026 describe Phase 2 as having started then, while the docs page says since October 2026. Frontend (client to load balancer) only. FIPS\_202205 policy: X25519MLKEM768 is also allowed when enabled. Clients without TLS 1.3 or X25519MLKEM768 are unaffected; the June 2026 forum post warns that buggy clients and middleboxes may fail on the larger ClientHello. Regions are not stated.
  [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls) · [Announcement](https://discuss.google.dev/t/announcing-quantum-safe-key-exchange-for-application-network-proxy-load-balancers/368669) · [KB or guide](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)

### Google Cloud network encryption (ALTS)

- **Other · ML-KEM**. Models: Google network stack. On by default. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: No action needed; this covers traffic inside Google's network stack only, so protect your own TLS and VPN paths separately.
  Vendor's wording: ML-KEM key exchange (quantum-confidential ALTS)
  Notes: Blog says all Google and select Google Cloud-native services are protected by default by Google Cloud network encryption using ML-KEM for key exchange, with no customer action. The roadmap lists Quantum-confidential ALTS as completed in 2025 and Quantum-authentic ALTS for 2026/2027. Scope is Google's internal service traffic, not customer VPN or customer workloads' own TLS.
  [Source, vendor docs](https://cloud.google.com/blog/products/identity-security/how-were-helping-customers-prepare-for-a-quantum-safe-future) · [KB or guide](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap)

### Google Cloud API endpoints

- **TLS · hybrid-ML-KEM**. Models: google.com and \*.googleapis.com. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use client libraries or tools built on BoringSSL or another stack that offers hybrid ML-KEM; confirm your API clients actually negotiate it.
  **Observed:** www.google.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:45 PM UTC, answered by Google Cloud (A records in Google's published ranges (gstatic.com/ipranges/goog.json)). Matches the claim.
  **Observed:** storage.googleapis.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:45 PM UTC, answered by Google Cloud (A records in Google's published ranges (gstatic.com/ipranges/goog.json)). Matches the claim.
  Vendor's wording: ML-KEM (FIPS 203) in hybrid mode
  Notes: Roadmap says Google Cloud API endpoints now offer quantum-safe key exchange, and that google.com and \*.googleapis.com have implemented ML-KEM in hybrid mode (listed as 2026, completed). The client must also offer the hybrid group; Client SDKs and gcloud CLI are on a 2026/2027 line. The exact hybrid group name is not stated.
  [Source, vendor docs](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap)

### Chrome and BoringSSL (client side)

- **TLS · X25519MLKEM768**. Models: Chrome desktop, X25519MLKEM768. From Chrome 131 (ML-KEM codepoint 0x11EC). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome current; for servers and load balancers behind it, enable hybrid ML-KEM so Chrome clients can use it.
  Vendor's wording: X25519MLKEM768 hybrid key exchange (TLS codepoint 0x11EC)
  Notes: Google's security blog says Chrome 131 changes from Kyber768+X25519 (0x6399) to ML-KEM768+X25519 (0x11EC). A Chromium commit dated December 4, 2024 says PostQuantumKyber (ML-KEM) was previously on by default only for desktop and now covers mobile. BoringSSL commit dated August 23, 2024 is titled Implement X25519MLKEM768 for TLS. The blog does not use the name X25519MLKEM768 itself.
  [Source, vendor announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [KB or guide](https://chromium.googlesource.com/chromium/src/+/ed1a8b05afa0cd16e9aa7e7c9b64041f8575f463)

## Planned or in preview

### Cloud KMS

- **Other · X25519MLKEM768**. Models: X-Wing hybrid KEM keys (software protection level). Preview (October 7, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Prefer X-Wing for new KEM keys in Cloud KMS, and confirm its current status in the KMS release notes before relying on it for production.
  Vendor's wording: KEM\_XWING (X25519 + ML-KEM-768 hybrid)
  Notes: The only dated status found for X-Wing is the September 23, 2025 release-note entry (Preview). The July 28, 2026 GA blog names ML-KEM but not X-Wing, and the algorithms page shows X-Wing as the recommended algorithm with no preview label, so current status may be GA; treat as unconfirmed. X-Wing is a draft IETF construction, not a NIST standard. Public key 1216 bytes, ciphertext 1120 bytes. Google recommends hybrid for most uses.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/key-encapsulation-mechanisms) · [Announcement](https://cloud.google.com/blog/products/identity-security/announcing-quantum-safe-key-encapsulation-mechanisms-in-cloud-kms)
- **Other · ML-KEM-768, ML-KEM-1024**. Models: Quantum-safe key import (BYOK) for software keys. Preview (August 6, 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Test quantum-safe key import for software keys; keep classical import wrapping for HSM-protected keys for now.
  Vendor's wording: HPKE import using X-Wing, ML-KEM-768 or ML-KEM-1024 with HKDF-SHA-256 and AES-256-GCM
  Notes: Preview entry dated August 6, 2026; announcement blog dated August 20, 2026. Applies to software-based keys only; the blog says nothing on HSM-protected imported keys. Roadmap lists Quantum-safe Key Import as a 2026 item.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/release-notes) · [Announcement](https://cloud.google.com/blog/products/identity-security/announcing-quantum-safe-key-import-in-cloud-kms) · [KB or guide](https://docs.cloud.google.com/kms/docs/quantum-safe-key-import)

### Cloud HSM (multi-tenant and single-tenant)

- **Data at rest**. Models: HSM-protected keys. Announced (target 2028 (roadmap post dated 2026-08-11)). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Use software-protected PQC keys in Cloud KMS for now and keep HSM keys classical until Google ships Quantum-Safe Cloud HSM (roadmap says 2028).
  Vendor's wording: none (PQC key types not offered at the HSM protection level)
  Notes: The roadmap lists Quantum-Safe Cloud HSM (FIPS 140-3 L3) as a 2028 item. The Cloud KMS algorithms page lists ML-DSA, SLH-DSA, ML-KEM and X-Wing for the software protection level only; its hsm, hsm-single-tenant, external and external-vpc tables for them are empty. The Cloud HSM page names FIPS 140-2 Level 3 only. HSM-protected keys therefore cannot use PQC today.
  [Source, vendor docs](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap) · [KB or guide](https://docs.cloud.google.com/kms/docs/algorithms)

### Cloud External Key Manager (EKM)

- **Data at rest**. Models: External and external-VPC keys. Announced (target 2028 (roadmap post dated 2026-08-11)). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Ask your external key manager vendor about PQC support and keep EKM-held keys classical until Google and the partner enable it (roadmap says 2028).
  Vendor's wording: none (PQC key types not offered for EKM)
  Notes: The roadmap lists External Key Management as a 2028 item and says Google will enable PQC orchestration for Workspace Client-side Encryption and External Key Managers, with partner enablement also 2028. The algorithms page leaves the external tables empty for PQC. The EKM docs page does not mention post-quantum algorithms; it says asymmetric signing keys are limited to a subset of KMS algorithms.
  [Source, vendor docs](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap) · [KB or guide](https://docs.cloud.google.com/kms/docs/ekm)

### Certificate Authority Service (CAS)

- **Other · ML-DSA, SLH-DSA**. Models: Private CA certificates. Announced (target 2027 (roadmap post dated 2026-08-11)). FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: not stated.
  What to do: Keep CAS CAs on ECDSA or RSA for now and plan a PQC root and intermediate in 2027 when Google ships it.
  **Claim check:** The October 2025 blog says CAS is enabling quantum-safe certificates, but the roadmap dates PQC certificates in CAS to 2027 and no CAS PQC option was found in the release notes.
  Vendor's wording: ML-DSA / SLH-DSA certificates (planned); current CA keys are RSA or ECDSA
  Notes: Roadmap lists Private CA (Certificate Authority Service) as a 2027 item to support ML-DSA/SLH-DSA (pure PQC) certificates. The October 30, 2025 blog says a phased approach is enabling quantum-safe certificates in CAS and that ML-DSA key support in KMS lays the foundation for signing root or intermediate CAs. The CAS release notes contain no PQC entry, and the CAS best-practices page names only ECDSA and RSA. No CAS PQC CA pool option was found.
  [Source, vendor docs](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap) · [Announcement](https://cloud.google.com/blog/products/identity-security/how-were-helping-customers-prepare-for-a-quantum-safe-future) · [KB or guide](https://docs.cloud.google.com/certificate-authority-service/docs/best-practices)

### Cloud VPN

- **IPsec / IKEv2**. Models: HA VPN (IPsec IKEv2). Announced (target 2026/2027 (roadmap post dated 2026-08-11)). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Do not rely on HA VPN for long-lived secrecy against store-now-decrypt-later; ask Google for a date, or run a PQC-capable VPN appliance in your VPC.
  Vendor's wording: none today; IKEv2 DH groups 2, 5, 14, 15, 16, 18, 19, 20, 21, 31 only
  Notes: The supported IKE ciphers page lists only classical Diffie-Hellman groups (including curve\_25519) and never mentions post-quantum, ML-KEM or RFC 9370. The Cloud VPN release notes (latest entry January 20, 2026) have no PQC entry. The August 11, 2026 roadmap lists Cloud VPN and Cloud Interconnect under a 2026/2027 line for protecting admin pathways against store-now-decrypt-later; it gives no mechanism or date for HA VPN specifically.
  [Source, vendor docs](https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/supported-ike-ciphers) · [Announcement](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap)

### OpenTitan (Google open-source root of trust)

- **Secure boot · ML-KEM, ML-DSA, SLH-DSA**. Models: First-generation OpenTitan part (made by Nuvoton); first generation; second generation in development. Announced (March 4, 2026). FIPS behavior not stated. Hybrid not stated. Runs in hardware. How to get it: not stated.
  What to do: No customer action; ask Google when OpenTitan reaches the Cloud hosts you run on.
  Vendor's wording: SLH-DSA secure boot (second generation targets ML-DSA and ML-KEM)
  Notes: Google's March 4, 2026 post says OpenTitan is shipping in commercially available Chromebooks and is the first commercially available open-source root of trust with SLH-DSA PQC secure boot. It says bring-up to deploy OpenTitan in Google's data centers is underway and expected later in 2026; the post does not name Google Cloud products. Hash-based, so not exposed to a lattice break. The post does not say whether first-generation silicon can change its algorithm after manufacture.
  [Source, vendor announcement](https://opensource.googleblog.com/2026/03/opentitan-shipping-in-production.html)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Cloud KMS

- **Crypto inventory**. Models: Asymmetric PQC insights dashboard. How to get it: none announced.
  What to do: Open the Cloud KMS overview dashboard to find asymmetric keys that need migration planning.
  Vendor's wording: n/a (reports asymmetric keys at risk from future quantum computers)
  Notes: Release note says the Cloud KMS overview dashboard Asymmetric PQC insights chart is generally available; it shows which asymmetric keys could be exposed to future quantum attacks.
  [Source, vendor docs](https://docs.cloud.google.com/kms/docs/release-notes)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Cloud KMS (Hybrid classical + PQC signatures)**: The digital signatures page says that because there is no standard for hybridizing post-quantum and classical signatures, only the standalone implementations are supported. The October 30, 2025 blog says Google is not yet offering a native API for combined signatures. [Source, vendor docs](https://docs.cloud.google.com/kms/docs/digital-signatures) · [Announcement](https://cloud.google.com/blog/products/identity-security/how-were-helping-customers-prepare-for-a-quantum-safe-future)
- **Cloud Load Balancing (Load balancer to backend (backend service TLS))**: The vendor says post-quantum key exchange is supported only for frontend TLS, between the client and the load balancer. The post-quantum TLS page says post-quantum key exchange is supported only for frontend TLS connections, that is, between the client and the load balancer. Google documents no post-quantum key exchange from the load balancer to backends. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls)
- **Cloud Load Balancing (Passthrough Network Load Balancers)**: The post-quantum TLS page lists seven supported load balancer types (global and classic Application, regional external Application, cross-region and regional internal Application, global external and classic proxy Network). Passthrough Network Load Balancers are not on the list. [Source, vendor docs](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls)
- **Cloud CDN (Cloud CDN)**: The Cloud CDN release notes have no post-quantum entry (the closest are TLS 1.3 entries from April 9, 2020 and February 18, 2025). The load balancer post-quantum page does not mention Cloud CDN, so whether CDN-served traffic through an external Application Load Balancer negotiates X25519MLKEM768 is not documented. [Source, vendor docs](https://docs.cloud.google.com/cdn/docs/release-notes)
- **Cloud Armor (Cloud Armor)**: The Cloud Armor release notes have no post-quantum entry. Cloud Armor policies attach to the load balancer, whose frontend TLS is covered above, but Google does not document any Cloud Armor PQC behavior. [Source, vendor docs](https://docs.cloud.google.com/armor/docs/release-notes)
- **Cloud Interconnect (MACsec for Dedicated and Cross-Site Interconnect)**: The MACsec overview supports two cipher suites with a pre-shared CAK and CKN you generate and load on both routers, hitless rotation for up to five keys, 10, 100 and 400 Gbps circuits (10 Gbps needs the account manager). It makes no quantum statement. The roadmap lists Cloud Interconnect on a 2026/2027 line but does not name MACsec. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/macsec-overview) · [Announcement](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap)
- **Titan hardware chip (Google Cloud data centers) (Titan root of trust)**: The Titan page says Titan firmware is signed by a key held in an offline HSM and verified by the boot ROM. It names no signature algorithm and has no post-quantum statement. Google says OpenTitan bring-up in Google data centers is underway (see the OpenTitan row). No Cloud TPU firmware-signing PQC statement was found. [Source, vendor docs](https://docs.cloud.google.com/docs/security/titan-hardware-chip)
