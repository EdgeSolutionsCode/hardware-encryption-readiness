# Keyfactor

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Certificates.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/keyfactor.csv](../data/vendors/keyfactor.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### EJBCA Enterprise (self-managed CA)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: EJBCA Enterprise software. From 9.1 (9.1.1 first generally available build). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to a current supported EJBCA Enterprise release (9.8 is the latest) and create a CA or certificate profile with an ML-DSA key type.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204) certificate and CA signing
  Notes: EJBCA 9.1 (November 2024) issues certificates with the final NIST ML-DSA and replaces the earlier Dilithium candidate algorithm. A CA can sign with ML-DSA, but the key recovery encryption key pair must still be RSA. Keys held in software crypto tokens; HSM-held PQC keys are a separate row. The docs do not state a FIPS 140 validation status for EJBCA itself. Releases 9.1 through 9.2.3 are listed on the supported-versions page under the no-longer-supported heading.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/9.3.2/ejbca-9-1-release-notes) · [Announcement](https://www.keyfactor.com/blog/entering-pqc-era-ejbca-signserver/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures)
- **Other · ML-KEM-512, ML-KEM-1024**. Models: EJBCA Enterprise software. From 9.1 (9.1.1 first generally available build). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use CMP with encrCert POP (or CA-generated keys) when you need certificates for ML-KEM keys; plan around the ML-KEM-768 gap if your protocol needs it.
  Vendor's wording: ML-KEM-512, ML-KEM-1024 key encapsulation public keys in certificates; CMP encrCert proof of possession
  Notes: Issues certificates for ML-KEM keys, which cannot sign, so PKCS#10 CSRs cannot be used; the doc points to CMP with encrCert POP, CA-generated keys or WS API public keys. The page lists only ML-KEM-512 and ML-KEM-1024. This is certificate issuance for KEM keys, not a key exchange EJBCA performs. ML-KEM is not offered as a CA signature algorithm (ECA-15236 removed it in 9.7).
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures) · [KB or guide](https://docs.keyfactor.com/ejbca/9.3.2/ejbca-9-1-release-notes)
- **Other · SLH-DSA**. Models: EJBCA Enterprise software. From 9.3. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to EJBCA 9.3 or later to issue SLH-DSA certificates; use 9.8 with an nShield Connect 5c if the key must sit in an HSM.
  Vendor's wording: SLH-DSA (FIPS 205), 12 parameter sets
  Notes: Adds SLH-DSA CA signing and issuance in software. Hardware-protected SLH-DSA keys arrived in 9.8 on the Entrust nShield Connect 5c only; the Supported Algorithms page lists Securosys Primus and nShield Connect 5c for SLH-DSA-SHA2-128F and no HSM for the other SLH-DSA variants. Interoperability page says SLH-DSA is not tested for TLS because it is expected to be too slow.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/9.3.3/ejbca-9-3-release-notes) · [Announcement](https://www.keyfactor.com/blog/another-step-into-the-pqc-future-inside-ejbca-9-3-and-signserver-7-3/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures)
- **Other · composite-ML-DSA**. Models: EJBCA Enterprise software. From 9.5. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to EJBCA 9.5 or later and use composite key types only for migration pilots until the IETF specification is final.
  Vendor's wording: Composite ML-DSA-44/65/87 combined with RSA, ECDSA, Ed25519 or Ed448 (IETF Composite ML-DSA draft)
  Notes: EJBCA 9.5 (February 2026) issues certificates with composite keys per the IETF draft (version 15 at release). Key recovery is not supported for composite keys in 9.5. Not every composite combination works on every HSM; the Supported Algorithms page lists HSMs only for MLDSA44-RSA2048-PSS-SHA256 (eight HSMs). Docs warn the IETF draft was not final when 9.5 shipped, so certificates may need reissuing when the standard finalizes.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/ejbca-9-5-release-notes) · [Announcement](https://www.keyfactor.com/spring-update-2026/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures)
- **Other · ML-DSA**. Models: EJBCA Enterprise software. From 9.1 (renamed Chimera in 9.5). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Do not start new Chimera deployments; move pilots to composite certificates in EJBCA 9.5 or later.
  Vendor's wording: Hybrid (Chimera) certificates: classical primary key plus ML-DSA alternative key in extensions
  Notes: The deprecation timeline lists Chimera CA and certificates as deprecated in EJBCA 9.8 with no removal version yet. The interoperability page says Chimera uptake stalled and there are no plans for dual keys in one PKCS#12. Replaced in practice by composite certificates.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/ejbca-deprecation-timeline) · [Announcement](https://www.keyfactor.com/blog/get-ready-for-post-quantum-with-new-ejbca-and-signserver-capabilities/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/ejbca-9-5-release-notes)
- **Other · ML-DSA-44, composite-ML-DSA**. Models: EJBCA Enterprise with HSM crypto token (P11NG or REST-based). From 9.3 (REST HSMs); 9.4 for Luna 7, nShield Connect, Utimaco, AWS KMS. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in hardware. How to get it: software update.
  What to do: Check your HSM model and firmware against the Supported Algorithms page before choosing ML-DSA-65 or -87, and test CRL signing at production size.
  **Claim check:** The 9.4 blog says PQC keys sit in FIPS-validated, hardware-backed environments; the pages do not show that the PQC algorithms are inside the HSMs' FIPS 140 validation scope.
  Vendor's wording: ML-DSA-44 and ML-DSA external-mu on selected HSMs; composite ML-DSA44-RSA2048-PSS on the same HSMs
  Notes: Supported Algorithms page lists for ML-DSA-44: AWS KMS, Crypto4A QxHSM, Entrust nShield Connect 5c, Fortanix DSM, Thales Luna 7, Thales TCT, Securosys Primus, Utimaco u.trust Anchor. As scraped, the ML-DSA-65 and ML-DSA-87 rows list no HSM. ML-DSA-EXTERNAL-MU (needed for large CRLs, since PQC signing is not hash-and-sign) is listed for AWS KMS, Thales Luna 7 and Utimaco u.trust Anchor; 9.7 adds PKCS#11 v3.3 external-mu with Securosys Primus and nShield 5c. The page says to confirm both HSM model and firmware. HSM crypto tokens require Enterprise as of 9.6.2.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/supported-algorithms) · [Announcement](https://www.keyfactor.com/blog/whats-new-in-keyfactor-ejbca-9-4-quantum-safe-planet-scale-appliance-ready/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures)
- **Other · LMS**. Models: EJBCA Enterprise software. From 9.4 (added); deprecated in 9.8. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: end of life.
  What to do: Do not build new designs on EJBCA LMS; use ML-DSA or SLH-DSA, and plan to move any LMS pilot.
  Vendor's wording: LMS (RFC 8554, NIST SP 800-208) with Utimaco HSM via P11NG
  Notes: 9.4 lists ECA-12415 'ML-DSA and LMS with Utimaco and P11NG'. EJBCA 9.8 (November 2026) deprecates LMS: 'Market experience confirms that stateful algorithms pose substantial deployment and operational challenges.' No removal version is set. No XMSS support was found in the release notes.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/ejbca-9-8-release-notes) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/ejbca-deprecation-timeline)
- **TLS**. Models: EJBCA Enterprise 9.8 (CA to RA/VA peer connections). From 9.8. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Upgrade to EJBCA 9.8 if your CA and RA/VA nodes talk over peer connections, and read the Supported Algorithms and peer connection docs for how to enable it.
  Vendor's wording: Quantum-safe key exchange between EJBCA CA and RA/VA nodes (mechanism not named)
  Notes: Release notes say 'Peer connections between EJBCA CA and RA/VA nodes can also use quantum-safe key exchange.' They do not name the algorithm, whether it is hybrid, or whether it is on by default; ECA-15208 'Use BCJSSE for outgoing Peer connections' may be related but is not tied to it on the page. Scope is node-to-node peer traffic, not browser or client TLS to the CA.
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/ejbca-9-8-release-notes)

### EJBCA Community (open source)

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: EJBCA Community 9.1 and later. From 9.1 (ML-DSA, ML-KEM); 9.3 (SLH-DSA). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use Community only for labs and pilots with software keys; use EJBCA Enterprise if the PQC key must sit in an HSM or you need support.
  Vendor's wording: ML-DSA, ML-KEM (Community 9.1, March 2025); SLH-DSA (Community 9.3, December 2025)
  Notes: Community 9.1 release notes say it 'includes support for NIST-approved quantum-safe algorithms ML-DSA and ML-KEM'; Community 9.3 adds SLH-DSA (12 parameter sets). Community uses the basic Java PKCS#11 provider and, as of 9.6.2, cannot use HSM crypto tokens at all, so PQC keys stay in software. The EJBCA Community README on GitHub (Keyfactor/ejbca-ce) says Community Edition 'is not intended for production use'. The KubeCon PQC announcement for Community was dated April 1, 2025 (not opened; the businesswire copy returned 403).
  [Source, vendor docs](https://docs.keyfactor.com/ejbca/9.3.2/ejbca-community-9-1-release-notes) · [KB or guide](https://docs.keyfactor.com/ejbca/9.4.2/ejbca-community-9-3-release-notes)

### EJBCA Hardware Appliance

- **Root of trust · ML-DSA**. Models: EJBCA Hardware Appliance 5.2 and later (Next Generation); Next Generation. From 5.2. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: firmware update.
  What to do: Run Hardware Appliance 5.2 or later and apply the HSM firmware update from the appliance web interface to use PQC keys in the built-in HSM.
  Vendor's wording: PQC support in built-in Thales Luna and Utimaco PCI HSMs via firmware update; ML-DSA key support
  Notes: Keyfactor's December 15, 2025 blog says Hardware Appliance 5.2 has 'Quantum support for the built-in Thales Luna and Utimaco PCI HSMs' through web-interface firmware updates. Software Appliance 2.9 (December 2025, EJBCA Enterprise 9.4.2) adds PQC-capable HSM firmware and drivers for Luna (Client Software 10.9.0) and Entrust Security World 13.9.0. The blog's feature statement was not matched to a 5.2 release-notes page I could open.
  [Source, vendor announcement](https://www.keyfactor.com/blog/whats-new-in-keyfactor-ejbca-9-4-quantum-safe-planet-scale-appliance-ready/) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/supported-versions)

### SignServer Enterprise

- **Other · ML-DSA, SLH-DSA**. Models: SignServer Enterprise 7.1 and later. From 7.1 (7.1.1 first generally available build). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade SignServer to 7.1.1 or later and create a signer worker with an ML-DSA or SLH-DSA key.
  Vendor's wording: ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) signing
  Notes: SignServer 7.1 (November 2024) adds NIST-approved ML-DSA and SLH-DSA and removes the experimental Dilithium and SPHINCS+ implementations (DSS-2856). Signing and verification use software keys. Used for code signing, document and timestamp signing; this CSV uses feature area other.
  [Source, vendor docs](https://docs.keyfactor.com/signserver/latest/signserver-7-1-release-notes) · [Announcement](https://www.keyfactor.com/blog/entering-pqc-era-ejbca-signserver/)
- **Other · ML-DSA, SLH-DSA**. Models: SignServer Enterprise 7.3 to 7.5 (container-based for 7.4). From 7.3 (Fortanix); 7.4 (Thales, Utimaco); 7.5 (Entrust nShield 5c). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: software update.
  What to do: Pick a SignServer release that lists your HSM (7.3 Fortanix, 7.4 Thales or Utimaco, 7.5 nShield 5c) and confirm HSM firmware supports ML-DSA.
  Vendor's wording: ML-DSA and SLH-DSA signing with keys in a PQC-capable HSM
  Notes: 7.3.2 (June 2025) was the first release with end-to-end testing against an HSM provider using ML-DSA and SLH-DSA (Fortanix CryptoToken). 7.4 (October 2025) says 'SignServer 7.4.0 supports Thales and Utimaco HSM in production environments' and is available only for container-based deployments. 7.5.0 (December 2025) adds ML-DSA with Entrust nShield 5c. The 7.4 and 7.5 pages do not name SLH-DSA.
  [Source, vendor docs](https://docs.keyfactor.com/signserver/latest/signserver-7-3-release-notes) · [Announcement](https://www.keyfactor.com/blog/another-step-into-the-pqc-future-inside-ejbca-9-3-and-signserver-7-3/) · [KB or guide](https://docs.keyfactor.com/signserver/latest/signserver-7-4-release-notes)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: SignServer Enterprise 7.6 and 7.7. From 7.6 (composite keys, February 2026); 7.7 (External-mu, May 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Use SignServer 7.7 or later for large-file ML-DSA signing through the PlainSigner with client-side hashing; wait for P11NG support before using that mode with an HSM.
  Vendor's wording: Composite signing keys (ML-DSA-44/65/87 plus classical); client-side hashing with External-mu for ML-DSA
  Notes: 7.6.0 says 'SignServer 7.6.0 adds support for creating composite keys.' 7.7 says 'SignServer introduces initial support for post-quantum client-side hashing' and 'Support for Composite signature in PlainSigner' (DSS-3535); External-mu is not yet supported on the P11NG crypto token ('Support will be expanded to P11NG Crypto Token in future release'). The Spring 2026 update page also lists composite certificates for timestamping and expanded PQC via PKCS#11 without a version number. SignServer 7.8 and 7.9 notes mention no PQC change.
  [Source, vendor docs](https://docs.keyfactor.com/signserver/latest/signserver-7-6-release-notes) · [Announcement](https://www.keyfactor.com/spring-update-2026/) · [KB or guide](https://docs.keyfactor.com/signserver/latest/signserver-7-7-release-notes)

### SignServer Community

- **Other · ML-DSA, SLH-DSA**. Models: SignServer Community 7.1 and later. From 7.1. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use SignServer Community 7.1 or later for lab testing of PQC signing; use Enterprise for production and HSM-backed keys.
  Vendor's wording: ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) signing
  Notes: Community 7.1 (April 2025) lists ML-DSA and SLH-DSA implementations, replacing the Dilithium and SPHINCS+ candidates, and upgrades Bouncy Castle to 1.79. HSM-held PQC keys and the Enterprise-only features were not checked for the Community edition.
  [Source, vendor docs](https://docs.keyfactor.com/signserver/7.6/signserver-community-7-1-release-notes)

### Keyfactor Command (certificate lifecycle management)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Keyfactor Command 24.4 and later. From 24.4 (January 2025); enrollment patterns in 25.2. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade Command to 25.2 or later, enable the ML-DSA key types in templates and enrollment patterns, and confirm the issuing CA supports them.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 as primary and alternative keys; hybrid CSR generation and hybrid certificate enrollment
  Notes: 24.4 adds hybrid CSR generation (standard primary key plus a post-quantum alternative key) and enrollment from those CSRs. 25.2 (June 2025) says 'Enrollment patterns now support configuration of ML-DSA keys as both primary and alternative keys'. Command orchestrates and requests PQC certificates from a CA; the CA (such as EJBCA) must support the algorithm. No Command PQC statement was found for versions before 24.4.
  [Source, vendor docs](https://software.keyfactor.com/Core-Hosted/current/Content/ReleaseNotes/Release252.htm) · [Announcement](https://www.keyfactor.com/blog/command-25-2-pqc-collaboration-more/) · [KB or guide](https://software.keyfactor.com/Core-Hosted/v25.2.2/Content/ReleaseNotes/Release244.htm)
- **Other · SLH-DSA**. Models: Keyfactor Command 25.3 and later. From 25.3 (September 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade Command to 25.3 or later if you plan hybrid SLH-DSA certificates, and confirm your CA can issue them.
  Vendor's wording: SLH-DSA primary and alternative keys; hybrid certificates using SLH-DSA
  Notes: 25.3 allows PFX and CSR enrollment and CSR generation with SLH-DSA primary and alternative keys. Blog dated October 1, 2025: 'Added support for hybrid certificates using the NIST-approved SLH-DSA algorithm.'
  [Source, vendor docs](https://software.keyfactor.com/Core-Hosted/current/Content/ReleaseNotes/Release253.htm) · [Announcement](https://www.keyfactor.com/blog/whats-new-in-keyfactor-command-25-3-flexibility-control-and-clarity/)
- **Other · ML-DSA**. Models: Keyfactor Command 26.2.1 and later. From 26.2.1 (2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Use Command 26.2.1 or later when your issuing CA is a DCOM-connected Microsoft CA and you want ML-DSA templates.
  Vendor's wording: ML-DSA via DCOM (Microsoft) CA connection; ML-DSA templates read from Active Directory
  Notes: Release Note Details v26.2.1 lists under Post Quantum: Feature 'DCOM CA ML-DSA support' and 'Command reads ML-DSA templates correctly from AD', plus fixes for ML-DSA policy settings. The page gives no release date or detail beyond titles.
  [Source, vendor docs](https://software.keyfactor.com/Core-OnPrem/Current/Content/ReleaseNotes/ReleaseNoteDetails-26_2_1.htm)

### Bouncy Castle Java (non-FIPS)

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: bcprov and related jars, release 1.79 and later. From 1.79 (October 2024); private key formats 1.81. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Move applications to Bouncy Castle 1.87 or later and re-test ML-KEM key handling if you used 1.86 or earlier.
  Vendor's wording: ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205); KEM support in CMS (RFC 9269)
  Notes: Release 1.79 supports the final NIST standards finalized August 2024, with signature context strings. The finalized PKCS#8 private key formats followed in 1.81 (June 9, 2025). Pure Java. 1.87 (November 11, 2026) is the current release and says ML-KEM and ML-DSA keys from other providers are now accepted and that ML-KEM key derivation changed in a way incompatible with 1.86. Not FIPS validated; see BC-FJA rows.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/latest-nist-pqc-standards-and-more-bouncy-castle-java-1-79/) · [KB or guide](https://www.bouncycastle.org/specifications.html)
- **Other · composite-ML-KEM, composite-ML-DSA**. Models: Release 1.83 and later. From 1.83 (December 2, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Use Bouncy Castle 1.83 or later (1.87 preferred) for composite certificate work.
  Vendor's wording: Composite ML-DSA signatures with classical algorithms (IETF Composite Signatures draft); composite ML-KEM via javax.crypto.KEM in 1.87
  Notes: 1.83 says 'The newly accepted IETF Composite Signatures draft is now supported' and adds CRMF/CMP challenge-response POP for KEM public keys. 1.87 adds composite ML-KEM through javax.crypto.KEM. The Keyfactor interoperability page says composite was updated to the final specification since BC 1.83.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-composite-signatures_unsigned-certificates_and_crmf-cmp-challenge-response) · [KB or guide](https://www.bouncycastle.org/resources/new-release-bouncy-castle-java-1-87/)
- **TLS · X25519MLKEM768**. Models: BCJSSE / TLS, release 1.81 and later. From 1.81 (hybrid and ML-KEM-only suites); 1.87 (X25519MLKEM768 first by default). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to Bouncy Castle 1.87 and configure applications to use BCJSSE so TLS 1.3 negotiates X25519MLKEM768.
  Vendor's wording: X25519MLKEM768 hybrid key exchange; ML-KEM-only cipher suites; DTLS 1.3 (opt-in) in 1.87
  Notes: 1.81 (June 9, 2025): 'The Java JSSE now includes TLS support for ML-KEM-only and hybrid ML-KEM/classical cipher suites.' 1.87: 'BCJSSE now offers the X25519MLKEM768 hybrid first by default, with no extra round trip.' Applications must use the BC provider and BCJSSE, not the JDK default TLS stack.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-bouncy-castle-java-1-87/) · [KB or guide](https://www.bouncycastle.org/resources/bouncy-castle-releases-java-1-81-and-c-net-2-6-1/)
- **Other · hybrid-ML-KEM**. Models: Release 1.87. From 1.87 (November 11, 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Treat the MLS suites as experimental until IANA assigns code points; use OpenPGP PQC keys only with peers that implement RFC 9980.
  Vendor's wording: OpenPGP post-quantum (RFC 9980); eleven post-quantum MLS cipher suites; HPKE with ML-KEM hybrids
  Notes: The MLS suites use placeholder private-use code points until IANA assigns them, so they will not interoperate with final code points. HQC now follows the team's 2026-10-12 specification and is incompatible with earlier releases; Classic McEliece is deprecated as no longer believed safe.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-bouncy-castle-java-1-87/) · [KB or guide](https://www.bouncycastle.org/releasenotes.html)
- **Other · LMS, XMSS**. Models: LMS/HSS and XMSS. From 1.87 notes LMS speed-up; older releases carry both. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: If you use BC LMS or XMSS, read the 1.87 release notes on GitHub before upgrading because the org.bouncycastle.pqc.crypto classes are removed.
  Vendor's wording: LMS/HSS (RFC 8554), XMSS (RFC 8391) stateful hash-based signatures
  Notes: BC's specifications page lists identifiers for HSS/LMS and XMSS. The 1.87 release notes say 'The old XMSS and LMS implementations under org.bouncycastle.pqc.crypto are removed', and the announcement says the first signature from a fresh LMS key at height 15 drops from 2.6 seconds to about a millisecond. I could not confirm which package now carries XMSS. Stateful schemes need careful state management.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-bouncy-castle-java-1-87/) · [KB or guide](https://www.bouncycastle.org/releasenotes.html)

### Bouncy Castle Java LTS

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: BC-LTS 2.73.x (based on BC 1.73). From 2.73.x. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use LTS 2.73.13 if you need API stability, and plan the move to the next LTS cycle that begins in 2027.
  Notes: The LTS download page says 'The LTS release now contains the new PQC algorithms ML-KEM, ML-DSA, and SLH-DSA' and that the 2.73.X line gets general updates until the end of 2027 and security-only patches until the end of 2028; the next LTS cycle starts in 2027. The LTS line keeps the older API, so newer 1.8x features (composite, BCJSSE hybrid TLS defaults) are not stated to be present. The latest release in this line is 2.73.13.
  [Source, vendor docs](https://www.bouncycastle.org/download/bouncy-castle-java-lts/)

### Bouncy Castle C# .NET (non-FIPS)

- **Other · ML-KEM, ML-DSA, SLH-DSA, HQC**. Models: BouncyCastle.Cryptography 2.5.0 and later. From 2.5.0 (December 2024). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update the BouncyCastle.Cryptography NuGet package to 2.7.0 or later to get current PQC support.
  Vendor's wording: ML-KEM, ML-DSA (with pre-hash), SLH-DSA (with pre-hash), signature contexts; 2.6.1 adds CMS SignedData with ML-DSA and SLH-DSA and updated HQC
  Notes: 2.5.0 (published December 4, 2024) introduced the NIST algorithms. 2.6.1 (June 9, 2025) added finalized PKCS#8 private key formats and CMS signatures.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/nist-pqc-support-and-more-bouncy-castle-c-net-2-5-0/) · [KB or guide](https://www.bouncycastle.org/resources/bouncy-castle-releases-java-1-81-and-c-net-2-6-1/)
- **TLS · hybrid-ML-KEM, ML-DSA, SLH-DSA**. Models: BouncyCastle.Cryptography 2.7.0 and later. From 2.7.0 (August 7, 2026). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update to BouncyCastle.Cryptography 2.7.0 and test hybrid TLS 1.3 against your peers; check which hybrid group it offers.
  Vendor's wording: Hybrid ML-KEM key exchange and ML-DSA/SLH-DSA authentication for TLS 1.3
  Notes: Announcement says 2.7.0 'introduces hybrid post-quantum key exchange and post-quantum authentication for TLS 1.3'. The page does not name the hybrid construction or say whether it is on by default; the 2.6.1 notes said C# already supported ML-KEM-only TLS.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-bouncy-castle-c-2-7-0/)

### Keyfactor Quantum Readiness (PQC Lab)

- **Other**. Models: PQC Lab readiness assessment. From n/a. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: none announced.
  What to do: Use the PQC Lab questionnaire as a conversation starter only, and do an actual cryptographic inventory for planning.
  Vendor's wording: Six-question self-assessment; no algorithms
  Notes: PQC Lab page: 'Answer six questions to understand what you have in place today'; results cover six areas and 'It is not a technical audit, compliance determination, certification, or migration plan.' The on-screen result is public; the full report is emailed after you give an email address. Keyfactor sells no separately named 'Quantum Readiness Assessment' on its public pages that I found.
  [Source, vendor docs](https://www.keyfactor.com/post-quantum-cryptography-lab/)
- **Other**. Models: PQC Lab Test Drive (free 30-day sandbox). From n/a. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: none announced.
  What to do: Sign up for the Test Drive to try ML-DSA certificate issuance and signing before touching production.
  Vendor's wording: Quantum-resilient certificates, code signing and lifecycle management (algorithms not named)
  Notes: The test drive page says 'Each Test Drive instance is available for 30 days', setup takes 20 to 30 minutes, and the first step is 'Sign up for the PQC Lab Test Drive' (an account is required; I did not sign up). It uses EJBCA and SignServer and names no EJBCA version or algorithm. Another source said the sandbox ran EJBCA Enterprise 9.2; that is not on this page. The test drive page is public; the lab itself needs a free account.
  [Source, vendor docs](https://docs.keyfactor.com/test-drives/latest/keyfactor-pqc-lab-test-drive)

## Planned or in preview

### Bouncy Castle Java FIPS (BC-FJA)

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: BC-FJA 2.2.0 stream (bc-fips-2.2.0.jar). From 2.2.0 (early access). Preview. Default not stated. Waiting on FIPS validation. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Ask Bouncy Castle or Keyfactor for the validation submission status before relying on 2.2.0 for FIPS-required PQC.
  Vendor's wording: ML-KEM, ML-DSA, SLH-DSA in approved mode (planned)
  Notes: Roadmap: 'Based on BC-FJA 2.0.0. Adds ML-KEM, ML-DSA, and SLH-DSA... Now in early access release. Currently under test.' It gives no submission date or certificate. Keyfactor's interoperability page says the BC FIPS libraries support the PQC private key format in 2.2.0. The 3.0.0 stream (early access) is based on 2.2.0.
  [Source, vendor docs](https://www.bouncycastle.org/fips_java_roadmap.html)

### Bouncy Castle C# .NET FIPS (BC-FNA)

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: BC-FNA 2.0.0 (planned). From 2.0.0. Announced. Default not stated. Waiting on FIPS validation. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Ask Bouncy Castle for a timeline if you need FIPS-validated PQC in .NET.
  Vendor's wording: ML-KEM, ML-DSA, SLH-DSA in approved mode (scheduled)
  Notes: Roadmap section 'Scheduled Additions for BC FIPS C# .NET 2.0.0' lists ML-KEM, ML-DSA and SLH-DSA under approved-mode algorithms, with 2.0.0 to be done under FIPS 140-3 and .NET Core. No release or validation date is stated.
  [Source, vendor docs](https://www.bouncycastle.org/fips_csharp_roadmap.html)

## Can't be upgraded

- **EJBCA Hardware Appliance (Legacy EJBCA Hardware Appliance (3.x line, 3.17 last); Legacy appliance)**: End of life; will not get Other. Replace legacy EJBCA Hardware Appliances with the Next Generation Hardware Appliance (5.x) before December 31, 2026. [Source, vendor docs](https://docs.keyfactor.com/hardware-appliance/latest/ejbca/hardware-appliance-3-16-1-release-notes) · [KB or guide](https://docs.keyfactor.com/ejbca/latest/supported-versions)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Keyfactor Command (certificate lifecycle management)

- **Crypto inventory**. Models: Keyfactor Command 24.4 and later. From 24.4 (ML-DSA inventory); 25.1 (OID-based discovery). How to get it: software update.
  What to do: Upgrade Command to 25.1 or later and run certificate discovery to list PQC and hybrid certificates by OID.
  Vendor's wording: Inventory of ML-DSA and hybrid certificates; extensible detection of non-standardized PQC algorithms by OID
  Notes: 24.4 notes say PQC certificates 'are supported for upload without private keys only'. 25.1 blog (April 22, 2025): 'Keyfactor Command now provides extensible support for non-standardized PQC algorithms' and shows the OID in certificate details on discovery. Inventory covers certificates Command can see, not every cryptographic use on a host; AgileSec covers that.
  [Source, vendor announcement](https://www.keyfactor.com/blog/into-the-pqc-future-keyfactor-25_1/) · [Announcement](https://www.keyfactor.com/press-releases/keyfactor-expands-post-quantum-security-capabilities-across-its-leading-cryptographic-solutions-portfolio/) · [KB or guide](https://software.keyfactor.com/Core-Hosted/v25.2.2/Content/ReleaseNotes/Release244.htm)

### Bouncy Castle Java (non-FIPS)

- **Crypto inventory**. Models: Release 1.87. From 1.87 (November 11, 2026). How to get it: software update.
  What to do: Set the quantum\_vulnerable property in a test environment to log classical algorithm use before the 2030 and 2035 dates in the NIST timetable.
  Vendor's wording: QuantumVulnerableConstraint (NIST IR 8547 timetable for RSA, DSA, DH, EC, EdDSA, X25519/X448); CBOM marks quantum-vulnerable assets at security level 0
  Notes: The constraint is installed through the org.bouncycastle.constraints.quantum\_vulnerable property and defaults to 'none', so nothing is refused unless a deployment opts in. Per the announcement: allowed, then logged after 2030, then refused after 2035 except for verification and decryption. Post-quantum algorithms report their NIST security category through PQCParameters.
  [Source, vendor announcement](https://www.bouncycastle.org/resources/new-release-bouncy-castle-java-1-87/) · [KB or guide](https://www.bouncycastle.org/releasenotes.html)

### Keyfactor AgileSec (crypto discovery and inventory)

- **Crypto inventory**. Models: AgileSec on-prem (self-hosted) and SaaS. How to get it: turn on a setting.
  What to do: Run AgileSec sensors across servers, code and endpoints to list quantum-vulnerable algorithms before choosing what to migrate first.
  Vendor's wording: Discovery of TLS certificates, SSH keys, tokens and algorithms; flags quantum-vulnerable cryptography
  Notes: Product page: 'identify weak, outdated, non-compliant, and quantum-vulnerable cryptography so teams can prioritize remediation'; sensors scan code, servers, endpoints, cloud workloads and network traffic, or reuse EDR and vulnerability tools. 'Choose AgileSec SaaS, hosted by Keyfactor, or a self-hosted deployment.' AgileSec SaaS was announced March 3, 2026. This is a discovery tool: it finds PQC gaps and implements no PQC itself. The product page does not mention CBOM. Documentation covers versions 3.4 to 3.6.7 and SaaS.
  [Source, vendor docs](http://www.keyfactor.com/products/cryptographic-discovery-inventory/) · [Announcement](https://www.keyfactor.com/press-releases/keyfactor-accelerates-enterprise-post-quantum-readiness-and-crypto-agility-amid-shrinking-certificate-lifespans/) · [KB or guide](https://docs.keyfactor.com/agilesec/latest/introduction)
- **Crypto inventory**. Models: AgileSec 3.6 and 3.6.1 (on-prem). From 3.6 (July 7, 2026). How to get it: software update.
  What to do: Upgrade AgileSec on-prem to 3.6 or later to get the improved PQC detection and CBOM export; request download credentials from your Keyfactor contact.
  Vendor's wording: PQC detection and reporting; CBOM export
  Notes: July 6, 2026 blog says PQC detection and reporting 'improves the accuracy and quality of identifying cryptographic assets' that may need later fixes and CBOM Export gives 'improved coverage and fidelity for cryptographic inventory reporting'. The public 3.6 release notes page mentions only a CBOM exporter performance change and not PQC detection; download links need credentials from a Keyfactor Customer Success Manager or Solutions Engineer (gate not opened). The release date July 7, 2026 comes from a Keyfactor support article I did not open.
  [Source, vendor announcement](https://www.keyfactor.com/blog/agilesec-3-6-gives-security-teams-more-visibility-more-control-and-a-faster-path-to-cryptographic-agility/) · [KB or guide](https://docs.keyfactor.com/agilesec/latest/agilesec-3-6-release-notes)
- **Crypto inventory**. Models: AgileSec with Keyfactor Command integration. From Spring 2026 platform update. How to get it: not stated.
  What to do: Ask your Keyfactor contact which AgileSec and Command versions turn on PQ-capability context.
  Vendor's wording: Enriched context in Command: network location, cipher usage, PQ capability; CBOM sensor
  Notes: Spring 2026 Platform Update page lists AgileSec 'enriched context (network location, cipher usage, PQ capability)' and 'Expanded sensors/connectors (e.g., MS SQL Server, CBOM, CrowdStrike and more)'. The page gives no version numbers or how-to.
  [Source, vendor announcement](https://www.keyfactor.com/spring-update-2026/)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **EJBCA Enterprise (self-managed CA) (EJBCA Enterprise software)**: The PQC keys and signatures page only mentions two stateful hash-based algorithms standardized in NIST SP 800-208 and IETF and does not name XMSS; no EJBCA release note mentions XMSS. [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/post-quantum-cryptography-keys-and-signatures)
- **EJBCA Community (open source) (EJBCA Community 9.6.2 and later)**: The vendor says HSM Crypto Tokens require EJBCA Enterprise as of 9.6.2, so HSM-held ML-DSA and SLH-DSA keys are not in Community. The generic PKCS#11 provider page states 'HSM Crypto Tokens require EJBCA Enterprise Edition as of EJBCA 9.6.2.' That removes HSM-held ML-DSA and SLH-DSA keys from Community. The ejbca.org comparison page, as scraped, was ambiguous about which column listed quantum-safe HSM support. [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/generic-pkcs-11-provider)
- **EJBCA Enterprise and Community (older releases) (EJBCA 9.0 and earlier (8.x, 7.x))**: Older release: the gear can update in place to a release with PQC. The supported-versions page lists 9.0 (support ended November 2025), 8.3.x (November 2025) and older as no longer supported. The 9.1 release notes say the standardized algorithms 'replace the candidate algorithms Dilithium and Kyber' that earlier versions had, so these releases carry only pre-standard experimental PQC. Keyfactor does not say in these pages that old versions will never get PQC; this row records end of support plus the 9.1 start of standard algorithms. The page labels 9.1 through 9.2.3 as no longer supported yet shows support until June 2026. [Source, vendor docs](https://docs.keyfactor.com/ejbca/latest/supported-versions) · [KB or guide](https://docs.keyfactor.com/ejbca/9.3.2/ejbca-9-1-release-notes)
- **EJBCA SaaS (EJBCA SaaS (cloud-hosted EJBCA))**: The EJBCA SaaS product page has no PQC, ML-DSA or quantum-safe statement beyond site navigation. The PQC Lab test drive (free sandbox) is a separate environment. No public statement was found of which EJBCA release or PQC algorithms run in the production SaaS. [Source, vendor docs](http://www.keyfactor.com/platform/keyfactor-ejbca-saas/)
- **Keyfactor PKI as a Service (PKIaaS) (Keyfactor PKI as a Service)**: The PKI as a Service page names no PQC algorithms or hybrid support. A May 6, 2025 award press release is headlined 'Pioneering Quantum-Resilient PKI-as-a-Service' but only says EJBCA Enterprise and SignServer Enterprise can issue quantum-ready and existing certificates from one environment; it names no algorithm. Claim check: The award headline calls the PKIaaS quantum-resilient, but the release names no algorithm and refers to the self-managed EJBCA Enterprise and SignServer Enterprise products. [Source, vendor docs](http://www.keyfactor.com/product/cloud-pki-as-a-service/) · [Announcement](https://www.keyfactor.com/press-releases/keyfactor-recognized-in-2025-global-infosec-awards-for-pioneering-quantum-resilient-pki-as-a-service/)
- **Bouncy Castle Java FIPS (BC-FJA) (BC-FJA 2.1.x (FIPS 140-3 certificate 4943))**: The vendor says ML-KEM, ML-DSA and SLH-DSA are planned for the separate 2.2.0 stream, not the FIPS-validated BC-FJA 2.1.x. NIST CMVP certificate 4943 (BC-FJA, FIPS 140-3 Level 1, initial validation 1/17/2025, updates 11/14/2025 and 11/10/2026, sunset 1/16/2030) lists no ML-KEM, ML-DSA or SLH-DSA in its approved algorithms. The roadmap puts those algorithms in the separate 2.2.0 stream. Caveat on the certificate: interim validation, SSP strengths depend on available entropy. [Source, vendor docs](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4943) · [KB or guide](https://www.bouncycastle.org/fips_java_roadmap.html)
- **Bouncy Castle C# .NET FIPS (BC-FNA) (BC-FNA 1.0.x (certificate 4416))**: The vendor says ML-KEM, ML-DSA and SLH-DSA are scheduled for BC-FNA 2.0.0, not the FIPS-validated 1.0.x, with no date given. The FIPS FAQ says the most recent C# FIPS release is BC-FNA 1.0.2 with NIST certificate 4416. The C# FIPS roadmap schedules ML-KEM, ML-DSA and SLH-DSA in approved mode for 2.0.0, which will be done under FIPS 140-3 on .NET Core; no date is given. I did not open certificate 4416 to confirm its algorithm list. [Source, vendor docs](https://www.bouncycastle.org/about/bouncy-castle-fips-faq/) · [KB or guide](https://www.bouncycastle.org/fips_csharp_roadmap.html)
- **Keyfactor Control (Keyfactor Control)**: The Keyfactor Control page appears only as an interface caption and has no product definition or PQC statement. The page's PQC content is navigation text and a link to the PQC Lab. [Source, vendor docs](http://www.keyfactor.com/platform/keyfactor-control/)
- **Keyfactor Remote Access (Keyfactor Remote Access)**: Searches found no Keyfactor product called Remote Access, so I found no public page to cite. It may not exist or may be named differently.
