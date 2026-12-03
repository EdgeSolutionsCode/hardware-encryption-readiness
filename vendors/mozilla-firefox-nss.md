# Mozilla Firefox and NSS

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: The Firefox browser and the NSS library.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/mozilla-firefox-nss.csv](../data/vendors/mozilla-firefox-nss.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Firefox (release channel)

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Desktop: Windows, macOS, Linux. From Firefox 132.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Firefox 132 or later (current release 161) and leave security.tls.enable\_kyber at its default; confirm the PostQuantumKeyAgreementEnabled policy is not set to false.
  Vendor's wording: X25519MLKEM768 (ML-KEM-768 + X25519 hybrid, TLS 1.3 key share; Mozilla prints it as mlkem768x25519)
  Notes: First Firefox with ML-KEM hybrid. Release notes (Oct 29, 2024): 'Added support for a post-quantum key exchange mechanism for TLS 1.3 (mlkem768x25519)'. Bug 1919097 (opened/verified): pref security.tls.enable\_kyber set true by default on desktop in the 132 branch; desktop only, not Android. Replaced the earlier xyber768d00 draft codepoint (bug 1918484). Current release is Firefox 161 (Nov 2026) with the same default. Implemented in NSS (libcrux ML-KEM 768 in freebl, NSS 3.105+). No published performance figure found. Mozilla's Firefox policy page says the browser offers the hybrid by default.
  [Source, vendor docs](https://www.firefox.com/en-US/firefox/132.0/releasenotes/?redirect_source=mozilla-org) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=1919097)
- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Desktop: HTTP/3 (QUIC). From Firefox 135.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Firefox 135 or later; no setting needed unless PostQuantumKeyAgreementEnabled was set to false.
  Vendor's wording: X25519MLKEM768 (mlkem768x25519) in QUIC/HTTP3 handshake
  Notes: Pref network.http.http3.enable\_kyber (pref exists since Firefox 128 per policy page); bug 1941041 enabled it in release for 135/136. Release notes Feb 4, 2025: 'post-quantum key exchange mechanism (mlkem768x25519) for HTTP/3'. Bug text says the change does not affect Android at that time. Earlier bug 1943471 found the group missing from QUIC Initial; Mozilla later treated it as duplicate of 1941041.
  [Source, vendor docs](https://www.firefox.com/en-US/firefox/135.0/releasenotes/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=1941041)
- **Other · hybrid-ML-KEM**. Models: Desktop and Android: WebRTC (DTLS 1.3). From Firefox 146.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Firefox 146 or later; peers must also offer DTLS 1.3 with ML-KEM for the key share to be used.
  Vendor's wording: ML-KEM key share in DTLS 1.3 handshake (WebRTC); pref media.webrtc.enable\_pq\_hybrid\_kex
  Notes: Release notes Dec 9, 2025: 'Firefox now supports ML-KEM for WebRTC, by sending a post-quantum (PQ) key share during the DTLS 1.3 handshake.' Release notes do not state whether it is hybrid or the default pref value; the admin policy page says Firefox uses the hybrid by default for TLS, HTTP/3 and WebRTC and lists media.webrtc.enable\_pq\_hybrid\_kex as controlled by PostQuantumKeyAgreementEnabled. Hybrid field is therefore from the pref name only.
  [Source, vendor docs](https://www.firefox.com/en-US/firefox/146.0/releasenotes/) · [KB or guide](https://firefox-admin-docs.mozilla.org/reference/policies/postquantumkeyagreementenabled/)
- **TLS · ML-KEM-1024**. Models: CNSA 2.0 ML-KEM-1024 (CNSA2KeyAgreementEnabled). From Firefox 154. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Where CNSA 2.0 applies, deploy a Firefox release channel at 154 or later and set CNSA2KeyAgreementEnabled=true; ESR cannot do this.
  Vendor's wording: ML-KEM-1024 key agreement for TLS; pref security.tls.enable\_mlkem1024 (from the admin policy page)
  Notes: Policy text: 'ML-KEM-1024 is not offered by default.' Independent of PostQuantumKeyAgreementEnabled. Admin notes for Firefox 154: 'Does not apply to the ESR.' NSS side: secp384r1mlkem1024 (hybrid) and mlkem1024 landed in NSS 3.118; whether the Firefox group offered is the hybrid or pure ML-KEM-1024 was not stated on the pages opened. Firefox 154 release date from release calendar (Aug 18, 2026).
  [Source, vendor docs](https://firefox-admin-docs.mozilla.org/reference/policies/cnsa2keyagreementenabled/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=2052296) · [KB or guide](https://firefox-admin-docs.mozilla.org/release-notes/version/firefox-154...latest/)

### Firefox for Android

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Android (release and beta). From Firefox for Android 145.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update Firefox for Android to 145 or later.
  Vendor's wording: X25519MLKEM768 (mlkem768x25519) in TLS 1.3 and HTTP/3
  Notes: Android notes (Nov 11, 2025): 'Added support for ML-KEM (mlkem768x25519) in TLS 1.3 and HTTP/3.' Bug 1989986 enabled it in beta and release on Android; a Nimbus feature postQuantumKeyExchangeEnabled can turn it off. Earlier Android builds (before 145) had it only in Nightly builds. Minimum Android OS version not checked.
  [Source, vendor docs](https://www.firefox.com/firefox/android/145.0/releasenotes/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=1989986)

### Firefox ESR

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: ESR 153 (153.0esr July 21, 2026; current ESR, 153.8 in Nov 2026). From Firefox ESR 153.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Standardize on ESR 153; verify negotiated group once with a test server and keep the PostQuantumKeyAgreementEnabled policy unset.
  Vendor's wording: X25519MLKEM768 (mlkem768x25519) TLS 1.3 and HTTP/3
  Notes: Inferred, not stated: 153.0esr release notes (opened) do not mention post-quantum; the default is carried from the 132 change (bug 1919097) and ESR 140 was shown to send the X25519MLKEM768 key share by default (bug 2008015, tested on 140.4.0esr). ESR 153 does NOT get ML-KEM-1024 (CNSA2KeyAgreementEnabled 'Does not apply to the ESR'; bug 2052296 says no backport). Policy page lists PostQuantumKeyAgreementEnabled for ESR since ESR 128.
  [Source, vendor docs](https://www.firefox.com/firefox/153.0esr/releasenotes/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=1919097) · [KB or guide](https://firefox-admin-docs.mozilla.org/reference/policies/postquantumkeyagreementenabled/)
- **TLS · ML-KEM-768, X25519MLKEM768**. Models: ESR 140 (140.0esr June 24, 2025; final build 140.17.0). From Firefox ESR 140.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: end of life.
  What to do: Move every ESR 140 install to ESR 153 now; it no longer gets security or algorithm updates.
  Vendor's wording: X25519MLKEM768 (mlkem768x25519) TLS 1.3 and HTTP/3
  Notes: Has the hybrid (bug 2008015 tested 140.4.0esr: X25519MLKEM768 is the most preferred group in the ClientHello). 140.0esr release notes do not mention it. ESR 140 is end of life: admin notes for Firefox 157 say 'Firefox ESR 140 goes out of support with this release. Firefox ESR 140.17.0 is its final build'; Firefox 158 admin notes confirm it is no longer supported. No further NSS/Firefox crypto updates will arrive on this branch.
  [Source, vendor docs](https://firefox-admin-docs.mozilla.org/release-notes/version/firefox-158/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=2008015) · [KB or guide](https://www.firefox.com/en-US/firefox/140.0esr/releasenotes/)

### Firefox enterprise policy

- **Management plane · Kyber**. Models: PostQuantumKeyAgreementEnabled (policies.json, GPO, macOS profile). From Firefox 127; ESR 128. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in software. How to get it: turn on a setting.
  What to do: Audit policies.json/GPO for PostQuantumKeyAgreementEnabled=false (set as a middlebox workaround) and remove it once the proxy handles the large ClientHello. Its Kyber key exchange is a pre-standard draft, not ML-KEM, and does not interoperate with ML-KEM peers.
  **Claim check:** Policy page lists 'Firefox Enterprise: available since 149', but admin release notes say Firefox Enterprise only entered early access with Firefox 158, so that field is unreliable.
  Vendor's wording: Switches security.tls.enable\_kyber, network.http.http3.enable\_kyber (128+), media.webrtc.enable\_pq\_hybrid\_kex
  Notes: Policy is optional: 'Firefox already uses a hybrid of X25519 and ML-KEM-768 by default, so most deployments don't need to set it.' Setting true or false locks the prefs. Mozilla cautions false removes protection against harvest-now-decrypt-later and should be a temporary workaround for middleboxes that choke on the large ClientHello. Windows key Software\\Policies\\Mozilla\\Firefox\\PostQuantumKeyAgreementEnabled (0x1/0x0).
  [Source, vendor docs](https://firefox-admin-docs.mozilla.org/reference/policies/postquantumkeyagreementenabled/) · [Announcement](https://www.firefox.com/en-US/firefox/128.0esr/releasenotes/)

### NSS (Network Security Services)

- **TLS · ML-KEM-768**. Models: NSS 3.105. From NSS 3.105. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Applications linking NSS (curl builds, Thunderbird, Linux distro packages) need NSS 3.105 or later to have the hybrid at all; 3.118 or later to get it by default.
  Vendor's wording: mlkem768x25519 in libssl; ML-KEM-768 in softoken/pk11wrap; libcrux ML-KEM 768 in FreeBL
  Notes: Release notes Sep 26, 2024: bug 1916525 'libssl support for mlkem768x25519', bug 1916524 'support for ML-KEM-768 in softoken and pk11wrap', bug 1866841 'Libcrux implementation of ML-KEM 768 to FreeBL'. First NSS with ML-KEM hybrid. Not the NSS default group until 3.118; Firefox 132 enabled it via its own pref. Performance figures not published in notes.
  [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_105.html)
- **Other · ML-DSA, Kyber**. Models: NSS 3.116. From NSS 3.116. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: No action; upgrade NSS to 3.118 or later for the default hybrid.
  Vendor's wording: ML-DSA key type and PKCS#11 mechanisms; PKCS#11 v3.2 KEM mechanisms; Kyber disabled
  Notes: Release notes Sep 11, 2025: bug 1983320 ML-DSA keys/mechanisms in PKCS#11 and OID support; bug 1965329 PKCS#11 v3.2 PQ functions and KEM mechanisms; bug 1983308 'disable kyber' (pre-standard Kyber removed). Library groundwork; no ML-DSA TLS use yet.
  [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_116.html)
- **TLS · ML-KEM-768, ML-KEM-1024, SecP256r1MLKEM768, SecP384r1MLKEM1024, ML-DSA**. Models: NSS 3.118. From NSS 3.118. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use NSS 3.118.1 or later for default hybrid key exchange and the NIST-curve hybrids.
  Vendor's wording: mlkem768x25519 made default; secp256r1mlkem768 and secp384r1mlkem1024 hybrids; mlkem1024 in freebl; ML-DSA sign/verify interfaces
  Notes: Release notes Nov 18, 2025: bug 1983313 'Make mlkem768x25519 the default', 'support secp256r1mlkem768', 'support secp384r1mlkem1024', 'add mlkem1024 support in freebl'; bug 1983320 'ML-DSA SGN and VFY interfaces'; bug 1991549 re-vendor libcrux ML-KEM. 3.118.1 fixes pk11wrap picking the wrong slot for CKM\_ML\_KEM mechanisms. Whether the default applies to servers (selfserv) as well as clients was not stated.
  [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_118.html)
- **Other · ML-KEM, ML-DSA**. Models: NSS 3.128. From NSS 3.128. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: NSS 3.128 or later is needed for a working ML-DSA software backend.
  Vendor's wording: libcrux ML-DSA vendored with freebl backend enabled; ML-DSA TLS tests; Wycheproof ML-KEM/ML-DSA tests
  Notes: Release notes Aug 26, 2026: bug 2060302 'vendor libcrux ML-DSA and enable the ML-DSA freebl backend'; bug 1983320 'ml-dsa tls tests'; bug 2060358 'wycheproof tests for ML-KEM and ML-DSA'; bug 2060301 re-vendored ML-KEM.
  [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_128.html)
- **Other · ML-KEM-1024, ML-DSA**. Models: NSS 3.134. From NSS 3.134. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Track NSS 3.134 for ML-DSA verification; Firefox ESR 153 users will not see it until a later ESR.
  Vendor's wording: ML-DSA signature verification in certificate chain validation (mozilla::pkix); ML-KEM end-entity keys in certutil; MLKEM1024 in tstclnt/selfserv
  Notes: Latest NSS per Mozilla's release index. Release notes Nov 18, 2026: bug 2068282 'Enable ML-DSA signature verification for certificate chain validation'; bug 2079584 'support ML-KEM end-entity keys in certutil' and 'ML-KEM certificates can only assert keyEncipherment'; bug 2092801 MLKEM1024 in tstclnt/selfserv. Index also labels 3.125.1 (Nov 2, 2026) as the latest NSS ESR; its notes contain no ML-KEM/ML-DSA lines, and the mapping to Firefox ESR 153 was not confirmed from Mozilla.
  [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_134.html) · [KB or guide](https://firefox-source-docs.mozilla.org/security/nss/releases/index.html)
- **Other · ML-KEM, ML-DSA**. Models: Rocky Linux 9 NSS Cryptographic Module (Ctrl IQ), CMVP certificate #5601. Works in FIPS mode. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: For FIPS 140-3 plus ML-KEM on NSS, check the vendor's NSS module and certificate; a different distro's certificate does not carry over.
  Vendor's wording: ML-KEM KeyGen and EncapDecap; ML-DSA KeyGen, SigGen, SigVer (CAVP A7786)
  Notes: NIST CMVP: FIPS 140-3 Overall Level 1, Active, initial validation Nov 23, 2026, sunset Nov 22, 2031, tested by atsec; module is Softoken and Freebl. This is a Ctrl IQ build of NSS, not Mozilla's. Whether the TLS hybrid is covered by the approved-service list was not read (Security Policy not opened). Vendor press release was not opened (connection failed).
  [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5601)

## Planned or in preview

### Firefox (release channel)

- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: Web Crypto API ML-KEM (SubtleCrypto encapsulate/decapsulate). From Firefox 157. Preview (September 29, 2026). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: No action for TLS; web developers can test it by enabling dom.webcrypto.encapsulation.enabled.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 for web apps; pref dom.webcrypto.encapsulation.enabled
  Notes: MDN 157 notes: shipping in 157 but disabled by default; enabled by default in Nightly. This is a JavaScript API for web apps, not browser TLS, so it does not change Firefox's own session keys. Release date Sep 29, 2026 from release calendar.
  [Source, vendor docs](https://developer.mozilla.org/en-US/Firefox/Releases/157)

## Can't be upgraded

- **Firefox ESR (ESR 115 on Windows 7, 8, 8.1)**: Not supported, per the vendor's own statement. Newer hardware is needed. Upgrade the OS to Windows 10 or later (the Firefox 161 minimum) and move to ESR 153; old Windows 7/8/8.1 PCs cannot run a Firefox with ML-KEM. [Source, vendor docs](https://www.firefox.com/en-US/firefox/115.46.0/releasenotes/) · [KB or guide](https://www.firefox.com/firefox/153.0esr/releasenotes/)
- **Firefox ESR (ESR 115 on macOS 10.12, 10.13, 10.14)**: Not supported, per the vendor's own statement. Newer hardware is needed. Upgrade to macOS 10.15 or later (or replace the Mac) and move to ESR 153. [Source, vendor docs](https://www.firefox.com/en-US/firefox/115.46.0/releasenotes/) · [KB or guide](https://www.firefox.com/en-US/firefox/161.0/system-requirements/)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Firefox for iOS (iPhone/iPad)**: Firefox for iOS 161.0 notes (opened) have no post-quantum/ML-KEM entry, and Mozilla's iOS notes do not describe NSS use. Mozilla did not say how iOS TLS is handled; Cloudflare's browser support table lists Firefox as Desktop 132+ and Android 145+ and has no iOS row for Firefox (it lists Safari/iOS 26 as system-wide). Not determined whether Firefox iOS web traffic gets X25519MLKEM768 from the Apple stack. Test against a server that reports the negotiated group. [Source, vendor docs](https://www.firefox.com/en-US/firefox/ios/notes/)
- **Firefox ESR (ESR 128 (128.0esr July 9, 2024; out of support with Firefox 143, Sep 16, 2025))**: Older release: the gear can update in place to a release with PQC. Firefox 143 admin notes: 'Firefox ESR 128 goes out of support with this release. Firefox ESR 128 users are upgraded to Firefox ESR 140.' Bug 1918484 (replace xyber768d00 with mlkem768x25519, Firefox 132) shows no ESR flags and no ESR 128 uplift; 128.0esr release notes list only the policy 'to control post-quantum key agreement for TLS'. Whether older ESR 128 builds offered the pre-final Kyber draft codepoint by default was not determined. This row records end of life, not a stated feature refusal. [Source, vendor docs](https://firefox-admin-docs.mozilla.org/release-notes/version/firefox-143/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=1918484) · [KB or guide](https://www.firefox.com/en-US/firefox/128.0esr/releasenotes/)
- **Firefox ESR (ESR 153 (153.x) and earlier ESR: ML-KEM-1024)**: The vendor says Firefox ESR does not support the ML-KEM-1024 key agreement policy, so ESR 153 and earlier ESR get no ML-KEM-1024. CNSA2KeyAgreementEnabled policy page: 'Firefox ESR: not supported'. Bug 2052296: ESR 153 flag unset; developer said the algorithm exists only in NSS 3.126 / Firefox 154 and a backport would need 'a very strong reason'. ESR 153 still offers X25519MLKEM768 (ML-KEM-768). Key exchange: not post-quantum ready. [Source, vendor docs](https://firefox-admin-docs.mozilla.org/release-notes/version/firefox-154...latest/) · [Announcement](https://bugzilla.mozilla.org/show_bug.cgi?id=2052296) · [KB or guide](https://firefox-admin-docs.mozilla.org/reference/policies/cnsa2keyagreementenabled/)
- **Firefox (release channel) (Post-quantum signatures (ML-DSA) in browser TLS/WebPKI)**: Cloudflare's browser table lists Firefox signatures as 'Not yet'. No Firefox release note opened mentions ML-DSA. The NSS library itself added ML-DSA verification for certificate chain validation in mozilla::pkix (NSS 3.134, Nov 18, 2026), which is library groundwork, not a Firefox web PKI feature. Mozilla did not publish a browser ML-DSA date that I found. [Source, third party](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/) · [KB or guide](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_134.html)
- **NSS (Network Security Services) (NSS 3.104 and earlier (including older ESR lines such as 3.90.x, 3.101.x))**: 3.105 (Sep 26, 2024) is the first release note listing ML-KEM; earlier releases have none. Which NSS branch ESR 115 or distro packages use was not confirmed. Many Linux distros ship NSS from their own branch; check the distro package version. Key exchange: not post-quantum ready. [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_105.html) · [KB or guide](https://firefox-source-docs.mozilla.org/security/nss/releases/index.html)
- **NSS (Network Security Services) (Upstream Mozilla NSS FIPS 140 validation)**: NSS release notes only mention FIPS in passing (3.118: bug 1988625 'Align FIPS interfaces count with array'). I found no Mozilla statement of a FIPS 140-3 validation for upstream NSS with ML-KEM; NIST lists distribution builds validated by their vendors (see next row). Firefox itself is not a validated module. [Source, vendor docs](https://firefox-source-docs.mozilla.org/security/nss/releases/index.html)
