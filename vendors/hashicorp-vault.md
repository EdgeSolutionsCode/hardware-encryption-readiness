# HashiCorp Vault

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Key management. Scope: HashiCorp Vault. HashiCorp is part of IBM.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/hashicorp-vault.csv](../data/vendors/hashicorp-vault.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Vault Community and Vault Enterprise (self-managed)

- **TLS · X25519MLKEM768**. Models: Vault 1.19.4 and later 1.19.x; 1.20.x; 1.21.x (software, no hardware). From 1.19.4 (May 16, 2025); also in 1.20.0 (June 25, 2025). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Vault 1.19.4 or later (current 2.2.x preferred) and confirm clients and load balancers negotiate X25519MLKEM768; a TLS-terminating proxy in front of Vault breaks the end-to-end PQC session.
  Vendor's wording: X25519MLKEM768 (hybrid X25519 + ML-KEM-768) in TLS 1.3 on the API/TCP listener, node-to-node cluster TLS, Vault Agent and external plugins built with Go 1.24+
  Notes: Changelog 1.19.4 and 1.20.0 (entry not tagged Enterprise): 'core: support for X25519MLKEM768 (post quantum key agreement) in the Go TLS stack'. Listener doc section 'Post-quantum key exchange': used for TLS 1.3 when the peer also supports it; falls back to classical X25519 otherwise; 'No configuration is required'; doc describes no switch to turn it off (Go's GODEBUG tlsmlkem=0 per go.dev/doc/go1.24 is the generic Go control; not Vault-documented). 1.19.4 is the first release with ML-KEM hybrid (built with Go 1.24.3). Vault publishes no performance figures. Certificates and signatures on the listener remain classical (RSA/ECDSA). A client that lacks the hybrid group negotiates classical X25519, so that session is NOT quantum-safe.
  [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md) · [KB or guide](https://developer.hashicorp.com/vault/docs/configuration/listener/tcp)
- **TLS · ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, ML-DSA**. Models: Vault 2.2.x current (2.2.2, November 12, 2026; built with Go 1.27.4); 2.0.x and 2.1.x built with Go 1.26.x. From 2.0.0 (April 14, 2026) through 2.2.2. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Stay on the latest 2.2.x patch so the Go TLS defaults keep current; ask HashiCorp which hybrid groups the listener offers if you must pin one.
  Vendor's wording: X25519MLKEM768 per Vault docs; Go 1.26+ also enables SecP256r1MLKEM768 and SecP384r1MLKEM1024 by default; Go 1.27 adds optional MLKEM1024 and ML-DSA TLS signature schemes
  Notes: Changelog: 2.2.2 'core: Bump Go version to 1.27.4'; 2.2.0 'Bump Go version to 1.27.1'; 2.1.0/2.0.x on Go 1.26.x. Vault docs name only X25519MLKEM768; the extra hybrid groups and Go 1.27 features come from the Go release notes (https://go.dev/doc/go1.26 and https://go.dev/doc/go1.27, both opened) and are NOT confirmed in Vault docs for the listener. Do not assume Vault listener accepts ML-DSA certificates (see separate row).
  [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md) · [KB or guide](https://developer.hashicorp.com/vault/docs/configuration/listener/tcp)

### Vault Enterprise Transit secrets engine

- **Other · ML-DSA, SLH-DSA**. Models: Vault Enterprise 2.1.0 and later (hybrid key type). From Vault Enterprise 2.1.0. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Prefer hybrid Transit signatures when migrating signing keys so a break of either algorithm family does not forge signatures; verify consumers can verify both.
  Vendor's wording: hybrid signature = ML-DSA (or SLH-DSA per changelog) + ECDSA P-256/P-384/P-521 or Ed25519; sign and verify
  Notes: API doc: type 'hybrid' (Enterprise) needs parameter\_set, hybrid\_key\_type\_pqc, hybrid\_key\_type\_ec; but the same page says of hybrid\_key\_type\_pqc 'Currently, ML-DSA is the only supported key type', while changelog 2.1.0 says 'Add support for SLH-DSA as the PQC component for Hybrid sign/verify operations' (https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md): the two disagree, ask HashiCorp. Docs do not say if hybrid is still experimental. 2.1.0 (September 1, 2026) adds SLH-DSA as hybrid component; earlier hybrid ML-DSA release not identified.
  [Source, vendor docs](https://developer.hashicorp.com/vault/api-docs/secret/transit) · [KB or guide](https://developer.hashicorp.com/vault/docs/secrets/transit)

### Vault PKI secrets engine

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Vault 2.2.0 and later (Community and Enterprise tagging unclear). From 2.2.0 (October 15, 2026). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to Vault 2.2.x to issue ML-DSA certificates in a lab; check that relying parties and OCSP/CRL paths accept ML-DSA before production, and ask HashiCorp whether Community Edition includes it.
  Vendor's wording: ML-DSA X.509 certificates and CAs: key\_type=ml-dsa, parameter\_set ml-dsa-44 (default), ml-dsa-65, ml-dsa-87
  Notes: Changelog 2.2.0 FEATURES (not tagged Enterprise): 'ML-DSA Support in PKI'. Release-notes page shows it in a feature list that sits under an 'Enterprise' label, so edition (Community vs Enterprise) is unconfirmed. PKI API doc: ML-DSA ignores key\_bits/signature\_bits; 'Ed25519 and ML-DSA backed CA's are not supported for OCSP requests'. Pure ML-DSA only; no composite or hybrid certificates. ML-DSA is lattice-based, so it falls under the December 2, 2026 disclosure; plan to keep CA keys swappable.
  [Source, vendor docs](https://developer.hashicorp.com/vault/api-docs/secret/pki) · [Announcement](https://www.hashicorp.com/en/blog/modernize-pki-improve-crypto-agility-and-prepare-for-post-quantum-readiness) · [KB or guide](https://developer.hashicorp.com/vault/docs/updates/release-notes)
- **Other · ML-KEM**. Models: Vault Enterprise 2.2.0 and later (CA key migration/BYOK). From 2.2.0 (October 15, 2026). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: When moving CA keys between Vault clusters on 2.2.0+ Enterprise, choose the ML-KEM wrap option rather than RSA/ECDH.
  Vendor's wording: ML-KEM used to wrap an exported CA private key (alongside RSA-OAEP-SHA256 and ECDH-ES)
  Notes: Changelog 2.2.0: 'PKI BYOK CA Key Migration (enterprise)': POST /pki/keys/:uuid/export wraps the CA key with a caller-supplied public key using RSA-OAEP-SHA256, ECDH-ES, or ML-KEM. Key-wrap for migration, not a session key exchange; ML-KEM parameter set not stated.
  [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md) · [KB or guide](https://developer.hashicorp.com/vault/api-docs/secret/pki)

### Vault Community Edition 1.x

- **TLS · X25519MLKEM768**. Models: Vault Community 1.19.x (last 1.19.5, May 30, 2025), 1.20.x (last 1.20.4, Sep 24, 2025), 1.21.x (last 1.21.4, Mar 5, 2026). From 1.19.4. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: end of life.
  What to do: Move Vault Community 1.x to Vault Community 2.x; 1.x Community has no releases after the versions listed.
  Vendor's wording: X25519MLKEM768 present in these last Community releases; no later fixes
  Notes: Derived from changelog headings: after these versions every 1.x release is labeled 'Enterprise' while 2.x releases (2.0.0 to 2.2.2) are unlabeled; the vendor pages I opened give no formal Community EOL notice (release-cadence page covers only Enterprise and HCP Vault Dedicated). A Community 1.x install gets no security fixes after these versions.
  [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md) · [KB or guide](https://developer.hashicorp.com/vault/docs/enterprise/release-cadence)

### Vault Agent (Vault Enterprise 'Vault Client' also includes Agent)

- **TLS · X25519MLKEM768**. Models: Vault Agent shipped in the Vault binary, 1.19.4 and later. From 1.19.4. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade Agent hosts to the same Vault 1.19.4+ or 2.x build as the servers.
  Vendor's wording: X25519MLKEM768 for TLS 1.3 between Agent and Vault
  Notes: Listener doc names 'Vault Agent' among peers that use X25519MLKEM768. Agent doc itself does not mention TLS key exchange or PQC. Vault Proxy not named in the listener doc (shares the binary; not confirmed). 2.2.2 notes: Vault Client is a client-only Enterprise edition including Agent and Proxy (beta since 2.2.0).
  [Source, vendor docs](https://developer.hashicorp.com/vault/docs/configuration/listener/tcp) · [KB or guide](https://developer.hashicorp.com/vault/docs/agent-and-proxy/agent)

### Vault barrier storage, Shamir seal, Transform (FF1)

- **Data at rest**. Models: Vault 2.x. From n/a. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: none announced.
  What to do: No action for AES-256 at rest; check how your seal key is wrapped (cloud KMS or HSM) since that key may be RSA or ECC.
  **Claim check:** Blog says Transform users 'are becoming equipped with PQC-readiness today', but FPE is symmetric and adds no post-quantum algorithm; being quantum-resistant here only means AES was already fine.
  Vendor's wording: AES-256 symmetric primitives; Transform moves FF3-1 to FF1 in 2.2.0
  Notes: Symmetric encryption (AES-256) is not broken by Shor-type attacks, but this adds no PQC algorithm; it says nothing about auto-unseal via cloud KMS/HSM wrapping keys, which I did not verify. Pointer: Vault 2.2 blog (https://www.hashicorp.com/en/blog/modernize-pki-improve-crypto-agility-and-prepare-for-post-quantum-readiness) says FF3-1 is limited to decrypting existing data.
  [Source, vendor announcement](https://www.hashicorp.com/blog/preparing-for-the-post-quantum-era-discover-and-prioritize-now)

## Planned or in preview

### Vault Enterprise Transit secrets engine

- **Other · ML-DSA**. Models: Vault Enterprise 1.19.x to 1.21.x (experimental period). From 1.19.0 (March 5, 2025). Preview (March 6, 2025). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Treat Transit ML-DSA as experimental on 1.19 to 1.21; test on a current 2.x Enterprise cluster before production and confirm status with HashiCorp.
  **Claim check:** Jul 13, 2026 HashiCorp blog (https://www.hashicorp.com/blog/preparing-for-the-post-quantum-era-discover-and-prioritize-now) says Transit supports ML-DSA, SLH-DSA and hybrid signatures without noting they are Enterprise-only or were experimental through 1.21.
  Vendor's wording: ML-DSA sign and verify (parameter sets 44, 65, 87)
  Notes: Enterprise-only key type 'ml-dsa'. 1.19 blog (March 6, 2025): 'experimental support for PQC ML-DSA sign and verify'; changelog repeats 'Experimental support for PQC signatures with ML-DSA in Transit' at 1.19.0 and 1.21.0. 2.x docs no longer carry the word experimental; 2.2.0 changelog: moved to Trail of Bits libraries and fixed bugs that blocked ML-DSA/SLH-DSA keys after policy reload. Signatures only; no encryption. Vault publishes no performance figures. FIPS page does not say whether ML-DSA keys are allowed in FIPS builds.
  [Source, vendor docs](https://developer.hashicorp.com/vault/docs/secrets/transit) · [Announcement](https://www.hashicorp.com/blog/vault-enterprise-1-19-reduces-risk-encryption-updates-automated-root-rotation) · [KB or guide](https://developer.hashicorp.com/vault/api-docs/secret/transit)
- **Other · SLH-DSA**. Models: Vault Enterprise 1.20.1 and later. From 1.20.1 (July 25, 2025). Preview (July 25, 2025). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use SLH-DSA Transit keys on Vault Enterprise 2.x if you want a non-lattice signature option; confirm maturity with HashiCorp.
  Vendor's wording: SLH-DSA sign and verify (12 SHA-2/SHAKE parameter sets, 128/192/256-bit, s and f variants)
  Notes: Changelog 1.20.1 and 1.21.0: 'Experimental support for PQC signatures with SLH-DSA in Transit'. Transit doc and API doc list slh-dsa as Enterprise with no experimental label in 2.x. Hash-based (not lattice), so the lattice attack disclosed December 2, 2026 does not apply to it. Large signatures; no vendor performance numbers.
  [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md) · [KB or guide](https://developer.hashicorp.com/vault/api-docs/secret/transit)
- **Other · ML-KEM**. Models: Transit encryption / key encapsulation (ML-KEM). From n/a. Announced (September 4, 2024). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: none announced.
  What to do: No ML-KEM encryption in Transit today; ask HashiCorp for a date before planning PQC encryption on Transit.
  **Claim check:** The 2024 plan implied ML-KEM in upcoming releases; none of the current Vault docs or changelog show an ML-KEM Transit key type.
  Vendor's wording: ML-KEM (Transit key type)
  Notes: Sept 4, 2024 plan: 'HashiCorp plans to adopt or build PQC implementations for the three NIST-established PQC algorithms' starting in Transit, with hybrid schemes later. As of the 2.x Transit and API docs (opened Dec 3, 2026) no ml-kem key type is listed; ML-KEM appears only as a key-wrap option for PKI CA key export (separate row).
  [Source, vendor announcement](https://www.hashicorp.com/en/blog/nist-s-post-quantum-cryptography-standards-our-plans)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Vault Enterprise Transit secrets engine

- **Crypto inventory**. Models: Vault Enterprise 2.2.0 and later (key algorithm change). From 2.2.0 (October 15, 2026). How to get it: software update.
  What to do: Upgrade Transit signing consumers to Enterprise 2.2.0+ and rotate to ML-DSA or hybrid key versions when verifiers are ready.
  Vendor's wording: Add a new key version with a different algorithm (e.g. ecdsa-p256 to ml-dsa) under the same key name
  Notes: Transit doc: 'Vault Enterprise 2.2.0 added support for changing the algorithm when creating a new key version'; new key type usages must match the old (signature to signature). Helps swap-by-update of signing keys without reconfiguring clients. Does not cover encryption keys.
  [Source, vendor docs](https://developer.hashicorp.com/vault/docs/secrets/transit) · [Announcement](https://www.hashicorp.com/en/blog/modernize-pki-improve-crypto-agility-and-prepare-for-post-quantum-readiness)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Vault Community and Vault Enterprise (self-managed) (Vault 1.18.x and earlier; 1.19.0 to 1.19.3 (Go 1.23.x builds))**: Older release: the gear can update in place to a release with PQC. Derived, not an explicit EOL notice: the first Vault entry for X25519MLKEM768 is 1.19.4 (changelog), and the release-cadence page says 'Vault introduces features in major and minor releases and does not backport features across releases.' Last 1.18 release in the changelog is 1.18.15 Enterprise. Go 1.23 note: https://go.dev/doc/go1.23 (opened). Key exchange: not post-quantum ready. [Source, vendor docs](https://developer.hashicorp.com/vault/docs/enterprise/release-cadence) · [KB or guide](https://raw.githubusercontent.com/hashicorp/vault/main/CHANGELOG.md)
- **Vault Enterprise FIPS 140-3 Inside builds (Vault Enterprise 1.19.4+ FIPS 140-3 Inside binaries (Enterprise Plus HSMs license; AMD64, glibc only))**: FIPS page names BoringCrypto version 7, NIST CMVP certificate #4735, and says nothing about ML-KEM, X25519MLKEM768 or ML-DSA. The Go FIPS page (https://go.dev/doc/security/fips140, opened) says crypto/tls ignores any key exchange that is not FIPS 140-3 approved, and does not list ML-KEM groups; so whether FIPS builds negotiate X25519MLKEM768 is unknown. Changelog 1.19.4/1.20.0: 'update to FIPS 140-3 cryptographic module in the FIPS builds'. FIPS page: 'No restrictions are placed on algorithms', so operator must avoid non-approved Transit key types. [Source, vendor docs](https://developer.hashicorp.com/vault/docs/enterprise/fips/fips1403) · [KB or guide](https://developer.hashicorp.com/vault/docs/enterprise/fips)
- **Vault PKI and Transit (Vault 1.x lines) (Vault Enterprise 1.19.x (LTS), 1.20.x, 1.21.x)**: Older release: the gear can update in place to a release with PQC. Release-cadence page: 'Vault introduces features in major and minor releases and does not backport features across releases.' LTS page: '1.19.x (LTS) and 1.21.x maintenance end April 30, 2027'; no end date is stated for 1.20.x and the page sends readers to the IBM lifecycle addendum (https://www.ibm.com/support/pages/node/7263986 returned only HCP Vault Secrets dates). 1.x lines do get ML-KEM hybrid TLS (1.19.4+) and Transit ML-DSA/SLH-DSA (experimental). [Source, vendor docs](https://developer.hashicorp.com/vault/docs/enterprise/release-cadence) · [KB or guide](https://developer.hashicorp.com/vault/docs/enterprise/lts)
- **Vault Secrets Operator (VSO) (VSO 1.0.0 to 1.6.2 (1.6.2 released October 21, 2026, built with Go 1.27.3))**: VSO changelog has Go bumps only (1.0.0 Go 1.24.7, 1.5.0 Go 1.26.5, 1.6.2 Go 1.27.3) and no PQC or TLS entries. That the operator negotiates X25519MLKEM768 with Vault is my inference from Go defaults, not a vendor statement; VSO releases before 1.0.0 were not checked. [Source, vendor docs](https://raw.githubusercontent.com/hashicorp/vault-secrets-operator/main/CHANGELOG.md)
- **HCP Vault Dedicated (HCP Vault Dedicated clusters (Essentials, Standard, Plus))**: HCP changelog (opened Dec 3, 2026): Vault 2.0.4 (Sept 11, 2026), 2.1.2 (Oct 14, 2026); no mention of ML-DSA, post-quantum or TLS. If clusters are on 2.1.x they lack PKI ML-DSA (2.2.0+). Upgrade policy: manual grace 90 days (major) and 30 days (minor), then automatic. Whether the HCP-managed endpoint negotiates X25519MLKEM768 is not documented. HCP changelog lists Vault 2.1.2 on October 14, 2026 with no 2.2 entry in the latest eight entries. [Source, vendor docs](https://developer.hashicorp.com/hcp/docs/vault/changelog) · [KB or guide](https://developer.hashicorp.com/hcp/docs/vault/versions)
- **Vault SSH secrets engine (SSH CA) (Signed SSH certificates)**: SSH CA signing is classical. Changelog (1.20.0 and 1.21.0) adds Enterprise managed-key signing of SSH keys, still classical per docs. OpenSSH host/client key exchange is outside Vault. [Source, vendor docs](https://developer.hashicorp.com/vault/docs/secrets/ssh/signed-ssh-certificates) · [KB or guide](https://developer.hashicorp.com/vault/docs/enterprise/managed-keys)
- **Vault Enterprise Managed Keys (PKCS#11 HSM, AWS KMS, Azure Key Vault, Google Cloud KMS) (Managed keys backing PKI, Transit and SSH engines)**: Vault doc lists supported backends PKCS#11, AWS KMS, Azure Key Vault and Google Cloud KMS and requires an Enterprise license; no mention of ML-DSA or other PQC. Entrust nShield interop page (https://nshielddocs.entrust.com/interops-docs/hashicorp-vault-enterprise/post-quantum-experiment.html, opened; Vault Enterprise 1.21.1 per PDF filename; nShield 5c firmware 13.8.4 / Connect XC firmware 13.8.3) only shows key generation with the nShield tool, not Vault signing with it. Transit managed\_key type exists in the API. [Source, vendor docs](https://developer.hashicorp.com/vault/docs/enterprise/managed-keys)
- **Vault TLS listener certificates (ML-DSA authentication) (Vault 2.x built with Go 1.27.x)**: Only a Go library capability; no Vault page states the listener or cluster TLS accept ML-DSA certificates. FIPS page lists only RSA and ECDSA TLS key types. Vault can issue ML-DSA certificates from PKI (separate row). [Source, third party](https://go.dev/doc/go1.27) · [KB or guide](https://developer.hashicorp.com/vault/docs/configuration/listener/tcp)
