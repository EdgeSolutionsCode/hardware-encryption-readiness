# OpenJDK

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: OpenJDK releases.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/openjdk.csv](../data/vendors/openjdk.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### OpenJDK (JDK upstream project)

- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: JDK 24 (retired non-LTS). From 24. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: end of life.
  What to do: Do not stay on JDK 24: move to JDK 25.0.5 or later, or JDK 27.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (FIPS 203) via KeyPairGenerator, KEM, KeyFactory; keytool support
  Notes: First JDK release with ML-KEM (JEP 496, GA 2025-03-18). JCA/JCE API only: nothing in JSSE/TLS used it in 24. Algorithm only, JEP does not claim a FIPS-validated module. JDK 24 is on the project's retired update-release list so it gets no further fixes. Key exchange is n/a on this API row; the JDK 24 TLS row covers sessions.
  [Source, vendor docs](https://openjdk.org/jeps/496) · [KB or guide](https://seanjmullan.org/blog/2025/04/07/jdk24)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: JDK 24 (retired non-LTS). From 24. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: end of life.
  What to do: Move to JDK 25.0.5 or later, or JDK 27, to get supported ML-DSA code.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204) via KeyPairGenerator, Signature, KeyFactory; keytool support
  Notes: First JDK release with ML-DSA (JEP 497). Not usable for JAR signing or TLS in 24 (JEP non-goals); pre-hash ML-DSA and context strings also non-goals. Retired update release.
  [Source, vendor docs](https://openjdk.org/jeps/497) · [KB or guide](https://seanjmullan.org/blog/2025/04/07/jdk24)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: JDK 25 LTS (25.0.0 and later). From 25. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use JDK 25.0.5 or later so ML-KEM code carries current fixes.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (FIPS 203)
  Notes: Inherited from JDK 24. JDK 25 GA 2025-09-16 and is an LTS release from most vendors per openjdk.org/projects/jdk/25. Private-key PKCS#8 default switched to seed encoding in 25u (JDK-8347938, present in 25.0.5): keys generated there may not load on older builds unless jdk.mlkem.pkcs8.encoding=expandedKey.
  [Source, vendor docs](https://openjdk.org/jeps/496) · [Announcement](https://openjdk.org/projects/jdk/25/) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-25.0.5.txt)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: JDK 25 LTS (25.0.0 and later). From 25. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use JDK 25.0.5 or later; plan JAR signing with ML-DSA for a later 25u or JDK 27.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204)
  Notes: Inherited from JDK 24. Signed-JAR support for ML-DSA (JDK-8349732, shipped in JDK 26) is in the jdk25u branch since 2026-11-02 but is NOT in jdk-25.0.5-ga or 25.0.5.1-ga (git compare), so it is expected in a later 25u release; no release named by the project.
  [Source, vendor docs](https://openjdk.org/jeps/497) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-25.0.5.txt)
- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: JDK 25 LTS (25.0.5 and 25.0.5.1). From 25.0.5. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update to JDK 25.0.5 or later, leave jdk.tls.namedGroups unset, and confirm the negotiated group in handshake debug output; test load balancers and middleboxes for large ClientHello handling.
  Vendor's wording: X25519MLKEM768 (on by default, most preferred); SecP256r1MLKEM768 and SecP384r1MLKEM1024 available but not default
  Notes: jdk-25.0.5-ga (commit date 2026-10-19) contains the JEP 527 backport (git compare 'ahead'); 25.0.5 release notes list it. Default client key shares: X25519MLKEM768 and x25519. Override list with -Djdk.tls.namedGroups or SSLParameters.setNamedGroups. Verify with -Djavax.net.debug=ssl:handshake and look for named group x25519mlkem768 in the ServerHello key\_share. Falls back silently to x25519 when the peer lacks the hybrid group. Hybrid keeps X25519 as a classical component; if ML-KEM were broken, only classical-strength protection remains. Pure (non-hybrid) ML-KEM TLS is a JEP 527 non-goal. No published handshake overhead in JEP 527. Red Hat's RHEL build disables hybrid in FIPS mode (see separate row); upstream FIPS behavior not documented.
  [Source, vendor docs](https://github.com/openjdk/jdk25u/releases/tag/jdk-25.0.5-ga) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-25.0.5.txt)
- **Other · ML-DSA**. Models: JDK 26 (non-LTS). From 26. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use jarsigner with -sigalg ML-DSA-65 on JDK 26 or later if you need quantum-resistant JAR signatures; verify consumers run JDK 26+.
  Vendor's wording: Signed JARs with ML-DSA (PKCS #7, RFC 9882) via jarsigner and JarSigner API
  Notes: JDK 26 GA 2026-03-17 (openjdk.org/projects/jdk). Source is Oracle-hosted Java SE 26 release notes; also described on Sean Mullan's blog (JDK-8349732). ML-DSA private-key encoding switch to seed arrived in JDK 27 (earlier releases use expandedKey).
  [Source, vendor docs](https://www.oracle.com/java/technologies/javase/26-relnote-issues.html) · [KB or guide](https://seanjmullan.org/blog/2026/03/16/jdk26)
- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: JDK 27 (non-LTS, current). From 27. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run JDK 27 (or 25.0.5+), leave jdk.tls.namedGroups unset, and confirm x25519mlkem768 in handshake debug; JDK 27 is non-LTS so plan the next LTS.
  Vendor's wording: X25519MLKEM768 (default, most preferred); SecP256r1MLKEM768, SecP384r1MLKEM1024 (not default; set via jdk.tls.namedGroups or SSLParameters.setNamedGroups)
  Notes: First release with hybrid TLS 1.3 key exchange in SunJSSE (JEP 527, GA 2026-09-15; current update 27.0.1.1 dated 2026-11-17). Default named groups: X25519MLKEM768, x25519, secp256r1, secp384r1, secp521r1, x448, ffdhe2048, ffdhe3072, ffdhe4096 (ffdhe6144/8192 dropped from default). Client sends X25519MLKEM768 and x25519 key shares. Hybrid only works when the peer also supports it; apps that pin named groups do not benefit. Pure ML-KEM TLS is a non-goal ('may in the future'); no non-lattice KEM found in JDK. Hybrid retains a classical X25519 component, so a break of ML-KEM leaves classical-only security. No published handshake overhead figure. Oracle release notes report ML-KEM +46-48% and ML-DSA +38-74% speedups from SHA-3 intrinsics (AVX-512 x86\_64).
  [Source, vendor docs](https://openjdk.org/jeps/527) · [Announcement](https://inside.java/2026/02/17/tls-post-quantum-hybrid-key-exchange/) · [KB or guide](https://www.oracle.com/java/technologies/javase/27-relnote-issues.html)
- **Other · ML-KEM, ML-DSA**. Models: JDK 27 (non-LTS, current). From 27. On by default. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: If ML-KEM/ML-DSA keys must be read by older JDKs, set jdk.mlkem.pkcs8.encoding / jdk.mldsa.pkcs8.encoding to expandedKey.
  Vendor's wording: ML-KEM and ML-DSA PKCS#8 private-key encoding: default now seed (RFC 9935 / RFC 9881); jdk.mlkem.pkcs8.encoding and jdk.mldsa.pkcs8.encoding = seed \| expandedKey \| both
  Notes: Compatibility trap, not a new algorithm: keys generated by 27 (and by 25.0.5, 21.0.13, 17.0.21 which carry JDK-8347938) are not accepted by older builds by default; set expandedKey and translate with KeyFactory.translateKey for older readers. Older keys remain readable.
  [Source, vendor docs](https://www.oracle.com/java/technologies/javase/27-relnote-issues.html) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-25.0.5.txt)
- **Other · LMS**. Models: JDK 27 (non-LTS, current). From 21 (verify-only, original); 27 (adds RFC 9858 parameter sets). FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use JDK's HSS/LMS only to verify signatures made elsewhere; JDK cannot create them.
  Vendor's wording: HSS/LMS signature verification (RFC 8554; RFC 9858 SHA-256/192 and SHAKE256 parameter sets added in 27); verification only, no signing or key generation
  Notes: Stateful hash-based signatures; the only non-lattice PQC primitive found in the JDK. KeyFactory/Signature support public keys and verification only. HSS/LMS verification first shipped in JDK 21 (Sean Mullan JDK 21 blog). Fits firmware/code-signature verification, not general signing.
  [Source, vendor docs](https://www.oracle.com/java/technologies/javase/27-relnote-issues.html) · [KB or guide](https://seanjmullan.org/blog/2026/09/15/jdk27)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: JDK 21 LTS (21.0.13 and later). From 21.0.13. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update to 21.0.13 or later if you need ML-KEM/ML-DSA APIs on JDK 21.
  Vendor's wording: ML-KEM-512/768/1024 (FIPS 203) and ML-DSA-44/65/87 (FIPS 204)
  Notes: Backport of JEP 496/497 code: the jdk21u JEP 496 commit (committed 2026-07-30) is contained in jdk-21.0.13-ga (git compare); the ML-DSA backport is also contained; 21.0.13 release notes list the private-key encoding change. Not in 21.0.12. Evidence commit: https://github.com/openjdk/jdk21u/commit/6de158a4cc3f099956af964392b0125bb5769376 . Signed-JAR ML-DSA (8349732, https://github.com/openjdk/jdk21u/commit/36059fcc7b94dc7242b51d06c5c3630d014e0f40) was committed 2026-11-30 and is not in 21.0.13.
  [Source, vendor docs](https://github.com/openjdk/jdk21u/releases/tag/jdk-21.0.13-ga) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-21.0.13.txt)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: JDK 21 LTS (21.0.13 and later). From 21.0.13. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Update to 21.0.13 or later for ML-DSA.
  Vendor's wording: ML-DSA-44/65/87 (FIPS 204)
  Notes: See ML-KEM row: ML-DSA JEP 497 commit is contained in jdk-21.0.13-ga (git compare). Not signed-JAR capable in 21.0.13.
  [Source, vendor docs](https://github.com/openjdk/jdk21u/releases/tag/jdk-21.0.13-ga) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-21.0.13.txt)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: JDK 17 LTS (17.0.21 and later). From 17.0.21. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update to 17.0.21 or later if you need ML-KEM/ML-DSA APIs on JDK 17.
  Vendor's wording: ML-KEM-512/768/1024 (FIPS 203) and ML-DSA-44/65/87 (FIPS 204)
  Notes: jdk-17.0.21-ga (2026-10-20) contains the JEP 496 and JEP 497 backports (git compare 'ahead'; 17.0.21 release notes list them, including 'Switch ML-DSA implementation to FIPS 204 final'). Not in 17.0.20. Evidence commit: https://github.com/openjdk/jdk17u/commit/a52c6bd7ad79bc3e7ef28dcada121ceffcb80175 . Signed-JAR ML-DSA (8349732, https://github.com/openjdk/jdk17u/commit/6cbce4b2983269c0a79eb954970a65727c91c1eb) committed 2026-12-01, not in 17.0.21.1.
  [Source, vendor docs](https://github.com/openjdk/jdk17u/releases/tag/jdk-17.0.21-ga) · [KB or guide](https://builds.shipilev.net/backports-monitor/release-notes-17.0.21.txt)
- **TLS**. Models: OpenJDK 25 LTS, Red Hat build (RHEL FIPS mode) - vendor build. From 25.0.5.1. On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. Runs in software. How to get it: software update.
  What to do: On RHEL in FIPS mode use Red Hat's 25.0.5.1 or later; expect classical-only TLS key exchange from this JDK until Red Hat enables hybrids under FIPS.
  Vendor's wording: Hybrid TLS 1.3 key exchange disabled when RHEL runs in FIPS mode
  Notes: Vendor-documented (Red Hat, not the OpenJDK project): advisory RHSA-2026:100573 (Nov 18, 2026, portable Linux builds) says hybrid key exchange added in 25.0.5 was being negotiated in FIPS mode and failing because the FIPS provider lacks hybrid support; 25.0.5.1 disables it in FIPS mode and replaces 25.0.5. Upstream 25.0.5.1 tag is a separate security hotfix. A RHEL tracker snippet suggesting SecP256r1/SecP384r1 hybrids work in FIPS but X25519MLKEM768 does not was seen only in search results and not opened, so not relied on.
  [Source, vendor docs](https://access.redhat.com/errata/RHSA-2026:100573)

## Planned or in preview

### OpenJDK (JDK upstream project)

- **Other · ML-DSA**. Models: JDK 25 LTS (jdk25u mainline, unreleased). From not yet in a GA tag. Announced (November 2, 2026). FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Do not rely on ML-DSA JAR signing in 25u yet; use JDK 26 or 27 for it today or wait for the next 25u release.
  Vendor's wording: ML-DSA signed JARs via jarsigner/JarSigner API (PKCS #7, RFC 9882)
  Notes: ML-DSA JAR-signing backport (8349732) was committed to jdk25u 2026-11-02 but is not in jdk-25.0.5-ga or jdk-25.0.5.1-ga (git compare: behind / diverged). No release version or date announced by the project.
  [Source, vendor docs](https://github.com/openjdk/jdk25u/commit/02b16ee25f8d89f72b7a2b86b4314805d409781f)
- **Other**. Models: JDK 26 (non-LTS). From 26. Announced (March 16, 2026). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. Runs in software. How to get it: none announced.
  What to do: Do not use JDK HPKE for quantum-resistant encryption yet; ask again after the IETF PQ HPKE RFC is published.
  Vendor's wording: HPKE (RFC 9180) classical KEM/KDF/AEAD only; PQC and PQ/T hybrid HPKE planned once the IETF draft is an RFC
  Notes: HPKE cipher added in 26 with traditional algorithms only. The plan to add post-quantum HPKE is stated on Sean Mullan's JDK 26 blog (no release or date given). Treat as not PQC today.
  [Source, vendor docs](https://www.oracle.com/java/technologies/javase/26-relnote-issues.html) · [KB or guide](https://seanjmullan.org/blog/2026/03/16/jdk26)
- **TLS · ML-DSA**. Models: JDK 28 (mainline, early access). From 28 (not GA). Preview (September 16, 2026). Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Do not plan on PQC certificates in Java TLS before JDK 28 GA; track the JDK 28 release.
  Vendor's wording: ML-DSA signature schemes for TLS 1.3 authentication (certificates and client auth); ML-DSA not allowed in TLS 1.2 (per added tests)
  Notes: Commit 8381641 'ML-DSA in TLS 1.3' landed in openjdk/jdk mainline 2026-09-16; it is not in jdk27u or jdk25u (GitHub commit search, 0 hits). openjdk.org lists JDK 28 as in development (no PQC JEP in its list). Not verified against a specific early-access build; no GA date stated by the project. Until it ships, JDK TLS servers cannot present PQC certificates.
  [Source, vendor docs](https://github.com/openjdk/jdk/commit/a31170a68b22784a2bd9c4a02edf9c0cfe4c0df0) · [Announcement](https://openjdk.org/projects/jdk/28/)
- **TLS · X25519MLKEM768**. Models: JDK 21 LTS (jdk21u mainline, unreleased). From after 21.0.13.1. Announced (November 13, 2026). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. Runs in software. How to get it: software update.
  What to do: JDK 21 has no hybrid TLS in any released build yet; stay on 21.0.13+ for ML-KEM APIs and watch the next 21u release, or move TLS-terminating apps to JDK 25.0.5+.
  Vendor's wording: X25519MLKEM768 and other JEP 527 hybrid groups (backport of JDK-8314323)
  Notes: Backport committed to jdk21u 2026-11-13 but NOT in jdk-21.0.13-ga or jdk-21.0.13.1-ga (git compare: behind / diverged). No release version or date announced by the project; default state expected to match 25u but not verified. Oracle's own JDK 21 builds have a separate stated plan (Oracle blog, not opened).
  [Source, vendor docs](https://github.com/openjdk/jdk21u/commit/198fb990321e2ab8be9c4f3715812f805cf44556)

## Can't be upgraded

- **OpenJDK (JDK upstream project) (JDK 24 (retired non-LTS))**: End of life; will not get Other. Do not stay on JDK 24: move to JDK 25.0.5 or later, or JDK 27. [Source, vendor docs](https://openjdk.org/jeps/496) · [KB or guide](https://seanjmullan.org/blog/2025/04/07/jdk24)
- **OpenJDK (JDK upstream project) (JDK 24 (retired non-LTS))**: End of life; will not get Other. Move to JDK 25.0.5 or later, or JDK 27, to get supported ML-DSA code. [Source, vendor docs](https://openjdk.org/jeps/497) · [KB or guide](https://seanjmullan.org/blog/2025/04/07/jdk24)
- **OpenJDK (JDK upstream project) (JDK 24 (retired non-LTS))**: End of life; will not get TLS. Upgrade to JDK 25.0.5 or later (LTS) or JDK 27 to get X25519MLKEM768 in TLS 1.3. [Source, vendor docs](https://openjdk.org/projects/jdk-updates/)
- **OpenJDK (JDK upstream project) (JDK 22 and JDK 23 (retired non-LTS))**: End of life; will not get Other. Upgrade to JDK 25.0.5 or later, or JDK 27. [Source, vendor docs](https://openjdk.org/projects/jdk-updates/)
- **OpenJDK (JDK upstream project) (JDK 25 LTS 25.0.0 to 25.0.4)**: Not supported, per the vendor's supported-models list for the PQC release. Update to 25.0.5 or later (25.0.5.1 current) to get X25519MLKEM768. [Source, vendor docs](https://github.com/openjdk/jdk25u/commit/83e90e7d76e9ca804384d47a4d529e91f79d8981)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### OpenJDK (JDK upstream project)

- **Crypto inventory**. Models: JDK 26 and later. From 26 (named-group listing); 25.0.5/27 (handshake debug check). How to get it: software update.
  What to do: Run java -XshowSettings:security:tls (JDK 26+) and a handshake debug trace to see whether hybrid groups are offered and negotiated.
  Vendor's wording: java -XshowSettings:security:tls lists enabled TLS named groups and signature schemes; javax.net.debug=ssl:handshake shows negotiated group
  Notes: Inventory aids: the -XshowSettings:security:tls output of named groups appears in JDK 26 (Sean Mullan JDK 26 blog); the handshake debug check for x25519mlkem768 is documented in the JDK 27 release notes and mirrored in 25.0.5 notes. Whether the -XshowSettings change is in 25.0.5 was not checked.
  [Source, vendor docs](https://www.oracle.com/java/technologies/javase/27-relnote-issues.html) · [KB or guide](https://seanjmullan.org/blog/2026/03/16/jdk26)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **OpenJDK (JDK upstream project) (JDK 26 (non-LTS))**: JDK 26 feature list contains no PQC TLS JEP and the jdk26u repo has no hybrid-key-exchange commit (GitHub commit search, 0 hits). A JDK 27 client offering X25519MLKEM768 to a JDK 26 server falls back to x25519. Key exchange: not post-quantum ready. [Source, vendor docs](https://openjdk.org/projects/jdk/26/)
- **OpenJDK (JDK upstream project) (JDK 17 LTS (all released builds))**: No hybrid-key-exchange or JEP 527 commit found in jdk17u (GitHub commit search, 0 hits) and none in 17.0.21 release notes. Oracle says it plans hybrid TLS for its own JDK 17 in 2027 (Sean Mullan JDK 27 blog / Inside Java post; Oracle builds only, not an upstream OpenJDK commitment). Key exchange: not post-quantum ready. [Source, vendor docs](https://github.com/openjdk/jdk17u/releases/tag/jdk-17.0.21-ga) · [Announcement](https://inside.java/2026/08/07/post-quantum-cryptography-in-long-term-support-jdk-releases/)
- **OpenJDK (JDK upstream project) (JDK 11 LTS (11u))**: jdk11u is listed as an active update release, but GitHub commit search of openjdk/jdk11u found no ML-KEM, ML-DSA or hybrid TLS commits (0 hits). Oracle states plans for its own JDK 11 and 8 builds (Sean Mullan JDK 27 blog, Inside Java post); 'second half of 2027' timing came only from a trade-press summary of an Oracle blog that I could not open, so not recorded as a date. No upstream OpenJDK statement either way, so not marked not-supported. Key exchange: not post-quantum ready. [Source, vendor docs](https://openjdk.org/projects/jdk-updates/) · [Announcement](https://inside.java/2026/08/07/post-quantum-cryptography-in-long-term-support-jdk-releases/)
- **OpenJDK (JDK upstream project) (JDK 8 (8u))**: GitHub commit search of openjdk/jdk8u found no ML-KEM, ML-DSA or hybrid TLS commits (0 hits). Vendor-specific plans exist only for Oracle's builds (see JDK 11 row). The KEM API that ML-KEM builds on arrived in JDK 21 (JEP 452, per JEP 527). Key exchange: not post-quantum ready. [Source, vendor docs](https://openjdk.org/projects/jdk8u/)
