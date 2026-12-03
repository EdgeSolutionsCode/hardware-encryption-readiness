# OpenSSL

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: OpenSSL project releases.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/openssl.csv](../data/vendors/openssl.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### OpenSSL

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: 3.5.x (LTS); n/a. From 3.5.0. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run OpenSSL 3.5.x or later (latest 3.5.10) and confirm with openssl s\_client -groups X25519MLKEM768; check that apps and proxies have not pinned their own group list.
  Vendor's wording: X25519MLKEM768 hybrid key exchange (ML-KEM-768 + X25519)
  Notes: First OpenSSL release with ML-KEM (released April 8, 2025). NEWS.md: default TLS supported groups list now includes and prefers hybrid PQC KEM groups; default keyshares offer X25519MLKEM768 and X25519 (3.5 branch ssl/t1\_lib.c default list: ?\*X25519MLKEM768 / ?\*X25519:?secp256r1 / ?X448:?secp384r1:?secp521r1 / ?ffdhe2048:?ffdhe3072). Applications that set their own group list override the default. Docs warn the larger ClientHello may not fit one TCP segment and some firewalls disrupt the handshake; workaround is prepending ?X25519MLKEM768 to the group list. Docs: CPU cost comparable to the classical ECDH group, key exchange messages roughly 1200 bytes. LTS supported until April 8, 2030. FIPS note: FIPS provider source marks X25519MLKEM768 fips=yes, but OSSL\_PROVIDER-FIPS says X25519 is not approved for key agreement under SP 800-56Arev3, so check with your assessor before treating hybrid mode as FIPS-approved.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md) · [Announcement](https://openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [KB or guide](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)
- **TLS · SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: 3.5.x (LTS); n/a. From 3.5.0. Opt-in: has to be turned on. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Add SecP256r1MLKEM768 or SecP384r1MLKEM1024 to the TLS group list where policy requires NIST-curve hybrids.
  Vendor's wording: SecP256r1MLKEM768 and SecP384r1MLKEM1024 hybrid key exchange
  Notes: Docs: OpenSSL 3.5 introduced three hybrid ECDH PQ groups (X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024). Only X25519MLKEM768 is in the 3.5 default list, so these two must be added to the group list. Docs: SecP384r1MLKEM1024 is substantially more CPU-intensive (P-384) and its key exchange messages are about 1700 bytes vs about 1200 bytes for the other two. FIPS provider source marks both fips=yes; X448MLKEM1024 is fips=no (unapproved).
  [Source, vendor docs](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/) · [Announcement](https://openssl-library.org/post/2025-04-08-openssl-35-final-release/)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: 3.5.x (LTS); n/a. From 3.5.0. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Applications that need standalone ML-KEM (not hybrid TLS) must be written or configured to use it on 3.5 or later.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (FIPS 203) via EVP KEM API
  Notes: NEWS.md: Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA). CHANGES.md: ML-KEM implementation based on BoringSSL, ported to C and integrated into the default and FIPS providers. Applications must call the API or CLI; standalone ML-KEM is not used by default TLS (only the hybrid group is). 3.6.0 added ML-KEM in CMS (KEMRecipientInfo, RFC 9629).
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md) · [Announcement](https://openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [KB or guide](https://docs.openssl.org/3.5/man7/OSSL_PROVIDER-FIPS/)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: 3.5.x (LTS); n/a. From 3.5.0. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Issue ML-DSA certificates and configure them explicitly if signature migration is wanted; plan for swap-by-update given the December 2, 2026 lattice disclosure.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204) signatures; X.509, CMS, TLS 1.3 signature algorithms
  Notes: CHANGES.md (3.5.0 section): Add ML-DSA as specified in FIPS 204, derived from BoringSSL code; TLS signature algorithm defaults now list all three ML-DSA variants first, so a peer holding an ML-DSA certificate can authenticate, but nothing uses ML-DSA unless a key and certificate are issued. Signatures only: no effect on session-key exchange. 4.0 adds per-key ML-KEM/ML-DSA encoding-format controls (CHANGES.md).
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md) · [Announcement](https://openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [KB or guide](https://docs.openssl.org/3.5/man7/OSSL_PROVIDER-FIPS/)
- **Other · SLH-DSA**. Models: 3.5.x (LTS); n/a. From 3.5.0. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use SLH-DSA where a non-lattice signature fallback is required; configure it explicitly.
  Vendor's wording: SLH-DSA (FIPS 205): SHA2 and SHAKE 128s/128f/192s/192f/256s/256f
  Notes: CHANGES.md: Add SLH-DSA as specified in FIPS 205. Hash-based signatures, so not affected by a lattice attack. Present in the FIPS provider. Signatures only; no key exchange. Not used by default.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md) · [Announcement](https://openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [KB or guide](https://docs.openssl.org/3.5/man7/OSSL_PROVIDER-FIPS/)
- **Other · ML-KEM, LMS**. Models: 3.6.x; n/a. From 3.6.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: end of life.
  What to do: 3.6 is out of support; move to 3.5.x LTS or 4.1.x.
  Vendor's wording: LMS signature verification (SP 800-208); ML-KEM in CMS (KEMRecipientInfo, RFC 9629)
  Notes: 3.6.0 released October 1, 2025. NEWS.md: LMS verify only (no signing), present in both FIPS and default providers. CHANGES.md: ML-KEM CMS support added in 3.6.0. 3.6 is NOT an LTS and its support ended November 1, 2026 (last release 3.6.5, September 29, 2026), so move to 3.5.x LTS or 4.1. A validated 140-3 FIPS provider does not exist for 3.6.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.6/NEWS.md) · [KB or guide](https://openssl-corporation.org/lifecycle.html)
- **TLS · X25519MLKEM768**. Models: 3.6.x; n/a. From 3.6.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: end of life.
  What to do: Move from 3.6 to 3.5.x LTS or 4.1.x; defaults stay the same.
  Vendor's wording: X25519MLKEM768 hybrid (default), other hybrid groups opt-in
  Notes: 3.6 branch default group list identical to 3.5 (checked ssl/t1\_lib.c on openssl-3.6). Branch end of life November 1, 2026 per OpenSSL Corporation lifecycle page; OpenSSL release strategy no longer lists 3.6 as supported.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.6/ssl/t1_lib.c) · [KB or guide](https://openssl-corporation.org/lifecycle.html)
- **TLS · ML-KEM-768, X25519MLKEM768, SecP256r1MLKEM768**. Models: 4.0.x; n/a. From 4.0.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use 4.0.4 or later only if you can rebuild applications; otherwise stay on 3.5.x LTS.
  Vendor's wording: X25519MLKEM768 (default keyshare), SecP256r1MLKEM768 and curveSM2MLKEM768 (default list, no keyshare)
  Notes: 4.0.0 released April 14, 2026; current patch 4.0.4 (December 1, 2026); supported until May 14, 2027 (non-LTS, 13 months). 4.0 default list: ?\*X25519MLKEM768:?SecP256r1MLKEM768:?curveSM2MLKEM768 / ?\*X25519:?secp256r1 / ?X448:?secp384r1:?secp521r1 / ?curveSM2 / ?ffdhe2048:?ffdhe3072 (ssl/t1\_lib.c, openssl-4.0 branch); client still sends keyshares for X25519MLKEM768 and X25519 only. 4.0 NEWS adds curveSM2MLKEM768 and Encrypted Client Hello (RFC 9849). 4.0.3 changed the FIPS provider so every fips=yes algorithm exposes an indicator; fips=no algorithms such as X448MLKEM1024 stay unapproved. No validated 140-3 FIPS provider exists for 4.0 (only 3.5.9 and 3.1.2). 4.0 is an API/ABI-incompatible major release (engines, SSLv3 removed), so applications may need rebuilding.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/master/NEWS.md) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **TLS · ML-KEM-768, X25519MLKEM768, SecP256r1MLKEM768**. Models: 4.1.x; n/a. From 4.1.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Newest line is 4.1.1; use it if you can rebuild for the 4.x API, otherwise 3.5.x LTS.
  Vendor's wording: X25519MLKEM768 (default keyshare), SecP256r1MLKEM768 and curveSM2MLKEM768 (default list)
  Notes: Current release line: 4.1.0 October 23, 2026; 4.1.1 December 1, 2026 (checked via GitHub releases, which list no newer tag); supported until November 23, 2027. Default group list identical to 4.0. No validated 140-3 FIPS provider exists for 4.1. 4.1 NEWS adds optimized ML-KEM/ML-DSA code (ppc64le, x86\_64) plus DTLS 1.3; no new PQC algorithms. 4.1.0 NEWS lists four open DTLS 1.3 issues.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-4.1/ssl/t1_lib.c) · [Announcement](https://github.com/openssl/openssl/releases/tag/openssl-4.1.1) · [KB or guide](https://openssl-library.org/source/)
- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: FIPS provider 3.5.9 (CMVP certificate #5586); n/a. From 3.5.9. Opt-in: has to be turned on. Works in FIPS mode. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: For FIPS 140-3 with PQC, build the validated 3.5.9 FIPS provider (certificate #5586) and operate it in approved mode.
  Vendor's wording: FIPS 140-3 validated module: ML-KEM KeyGen/EncapDecap, ML-DSA KeyGen/SigGen/SigVer, SLH-DSA KeyGen/SigGen/SigVer
  Notes: NIST CMVP page: OpenSSL FIPS Provider, The OpenSSL Corporation, FIPS 140-3 Level 1, Active, initial validation 11/13/2026 (Lightship Security) with updates 11/20/2026 and 11/25/2026, sunset 11/12/2031, 'when operated in approved mode'. Approved algorithm list under A9077 includes the ML-KEM, ML-DSA and SLH-DSA entries above; LMS is not listed. openssl-library.org/source/ lists 3.5.9 as the validated version (certificate #5586). The CMVP page does not list the hybrid X25519MLKEM768 as a separate algorithm, and the module's version string is not on the CMVP page. Validation covers 3.5.9 specifically; other 3.5.x builds must not build their own FIPS provider and instead use the validated one.
  [Source, vendor docs](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [KB or guide](https://openssl-library.org/source/)

## Planned or in preview

### OpenSSL

- **TLS · ML-KEM-512, hybrid-ML-KEM**. Models: 4.2 (master branch, unreleased); n/a. From 4.2 (under development). Announced. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: No action; watch the 4.2 release notes.
  Vendor's wording: MLKEM512X25519 and SecP256r1MLKEM512 hybrid TLS groups (draft IANA codepoints)
  Notes: Appears only in master CHANGES.md and the master SSL\_CTX\_set1\_curves man page ('OpenSSL 4.2 introduced support for two additional hybrid groups'); 4.2 has no release date and the NEWS section is still 'under development'. Weaker ML-KEM-512 level, so treat as not recommended. Default state not stated.
  [Source, vendor docs](https://github.com/openssl/openssl/blob/master/CHANGES.md) · [KB or guide](https://docs.openssl.org/master/man3/SSL_CTX_set1_curves/)

## Can't be upgraded

- **OpenSSL (3.6.x; n/a)**: End of life; will not get Other. 3.6 is out of support; move to 3.5.x LTS or 4.1.x. [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.6/NEWS.md) · [KB or guide](https://openssl-corporation.org/lifecycle.html)
- **OpenSSL (3.6.x; n/a)**: End of life; will not get TLS. Move from 3.6 to 3.5.x LTS or 4.1.x; defaults stay the same. [Source, vendor docs](https://github.com/openssl/openssl/blob/openssl-3.6/ssl/t1_lib.c) · [KB or guide](https://openssl-corporation.org/lifecycle.html)
- **OpenSSL (1.1.1; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (3.0 (LTS); n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (3.1; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (3.2; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (3.3; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (3.4; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS (supported until April 8, 2030) or 4.1.x to get hybrid ML-KEM by default. [Source, vendor docs](https://openssl-corporation.org/lifecycle.html) · [KB or guide](https://openssl-library.org/policies/releasestrat/)
- **OpenSSL (1.0.2; n/a)**: End of life; will not get TLS. Upgrade to OpenSSL 3.5.x LTS or 4.1.x. [Source, vendor docs](https://openssl-library.org/policies/releasestrat/)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **OpenSSL (FIPS provider 3.1.2 (CMVP certificate #4985) and 3.0.x (certificate #4282); n/a)**: NIST CMVP page for #4985 (3.1.2, FIPS 140-3, validated March 11, 2025, sunset March 10, 2030) lists no PQC algorithms. openssl-library.org/source/ says other releases may use the validated provider, for example build OpenSSL 3.5 with the 3.1.2 FIPS provider, so TLS then runs without ML-KEM inside FIPS. The 3.0.x entries are FIPS 140-2 (certificate #4282). Key exchange: not post-quantum ready. [Source, vendor docs](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4985) · [KB or guide](https://openssl-library.org/source/)
