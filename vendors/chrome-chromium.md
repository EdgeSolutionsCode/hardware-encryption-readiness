# Google Chrome and Chromium

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: The Chrome browser and the Chromium project.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/chrome-chromium.csv](../data/vendors/chrome-chromium.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Chrome desktop

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Windows (10 or later; Server 2016 or later; ARM needs Windows 11). From Chrome 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome on Stable (or Extended Stable) at version 131 or later and test that TLS inspection firewalls and proxies pass the larger ClientHello; nothing to enable, and from Chrome 147 there is no policy to turn it off.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC
  Notes: Chrome 131 ML-KEM enabled by default on Windows, Mac, Linux, ChromeOS and Android (Chromium Q4 2024 security update, quoted: 'ML-KEM is now enabled by default in Chrome on Windows, Mac, Linux, ChromeOS, and Android, as of Chrome 131'). Google reported the earlier Kyber draft added a 4% median TLS handshake latency on desktop. FIPS interaction not stated by Google (Chrome uses BoringSSL). Offers the group in every TLS 1.3/QUIC ClientHello; server must also support it to negotiate. Certificates/signatures stay classical (no PQ authentication). Larger ClientHello can break buggy middleboxes (see middlebox row). Current Stable is Chrome 159 (Chrome Version History API, Dec 2, 2026). Windows 7, 8, 8.1, Server 2012 and 2012 R2 are covered by a separate row.
  [Source, vendor docs](https://www.chromium.org/Home/chromium-security/quarterly-updates/) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)
- **TLS · ML-KEM-768, X25519MLKEM768**. Models: macOS 13 Ventura and up. From Chrome 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome on Stable (or Extended Stable) at version 131 or later and test that TLS inspection firewalls and proxies pass the larger ClientHello; nothing to enable, and from Chrome 147 there is no policy to turn it off.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC
  Notes: Chrome 131 ML-KEM enabled by default on Windows, Mac, Linux, ChromeOS and Android (Chromium Q4 2024 security update, quoted: 'ML-KEM is now enabled by default in Chrome on Windows, Mac, Linux, ChromeOS, and Android, as of Chrome 131'). Google reported the earlier Kyber draft added a 4% median TLS handshake latency on desktop. FIPS interaction not stated by Google (Chrome uses BoringSSL). Offers the group in every TLS 1.3/QUIC ClientHello; server must also support it to negotiate. Certificates/signatures stay classical (no PQ authentication). Larger ClientHello can break buggy middleboxes (see middlebox row). Current Stable is Chrome 159 (Chrome Version History API, Dec 2, 2026). macOS 12 and older covered by a separate row.
  [Source, vendor docs](https://www.chromium.org/Home/chromium-security/quarterly-updates/) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)
- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Linux (64-bit Ubuntu 18.04+, Debian 10+, openSUSE 15.5+, Fedora 39+; Intel or ARM). From Chrome 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome on Stable (or Extended Stable) at version 131 or later and test that TLS inspection firewalls and proxies pass the larger ClientHello; nothing to enable, and from Chrome 147 there is no policy to turn it off.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC
  Notes: Chrome 131 ML-KEM enabled by default on Windows, Mac, Linux, ChromeOS and Android (Chromium Q4 2024 security update, quoted: 'ML-KEM is now enabled by default in Chrome on Windows, Mac, Linux, ChromeOS, and Android, as of Chrome 131'). Google reported the earlier Kyber draft added a 4% median TLS handshake latency on desktop. FIPS interaction not stated by Google (Chrome uses BoringSSL). Offers the group in every TLS 1.3/QUIC ClientHello; server must also support it to negotiate. Certificates/signatures stay classical (no PQ authentication). Larger ClientHello can break buggy middleboxes (see middlebox row). Current Stable is Chrome 159 (Chrome Version History API, Dec 2, 2026). Distro-packaged Chromium builds may differ; see Chromium row.
  [Source, vendor docs](https://www.chromium.org/Home/chromium-security/quarterly-updates/) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)

### Chrome browser on ChromeOS

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: ChromeOS (managed Chromebook/Chromebox/Chromebase). From Chrome 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome on Stable (or Extended Stable) at version 131 or later and test that TLS inspection firewalls and proxies pass the larger ClientHello; nothing to enable, and from Chrome 147 there is no policy to turn it off.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC
  Notes: Chrome 131 ML-KEM enabled by default on Windows, Mac, Linux, ChromeOS and Android (Chromium Q4 2024 security update, quoted: 'ML-KEM is now enabled by default in Chrome on Windows, Mac, Linux, ChromeOS, and Android, as of Chrome 131'). Google reported the earlier Kyber draft added a 4% median TLS handshake latency on desktop. FIPS interaction not stated by Google (Chrome uses BoringSSL). Offers the group in every TLS 1.3/QUIC ClientHello; server must also support it to negotiate. Certificates/signatures stay classical (no PQ authentication). Larger ClientHello can break buggy middleboxes (see middlebox row). Current Stable is Chrome 159 (Chrome Version History API, Dec 2, 2026). ChromeOS devices past Auto Update Expiration are covered by a separate row. Device policy DevicePostQuantumKeyAgreementEnabled (ChromeOS 128-146) was also temporary.
  [Source, vendor docs](https://www.chromium.org/Home/chromium-security/quarterly-updates/) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)

### Chrome for Android

- **TLS · ML-KEM-768, X25519MLKEM768**. Models: Android 10 or later. From Chrome 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep Chrome on Stable (or Extended Stable) at version 131 or later and test that TLS inspection firewalls and proxies pass the larger ClientHello; nothing to enable, and from Chrome 147 there is no policy to turn it off.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC
  Notes: Chrome 131 ML-KEM enabled by default on Windows, Mac, Linux, ChromeOS and Android (Chromium Q4 2024 security update, quoted: 'ML-KEM is now enabled by default in Chrome on Windows, Mac, Linux, ChromeOS, and Android, as of Chrome 131'). Google reported the earlier Kyber draft added a 4% median TLS handshake latency on desktop. FIPS interaction not stated by Google (Chrome uses BoringSSL). Offers the group in every TLS 1.3/QUIC ClientHello; server must also support it to negotiate. Certificates/signatures stay classical (no PQ authentication). Larger ClientHello can break buggy middleboxes (see middlebox row). Current Stable is Chrome 159 (Chrome Version History API, Dec 2, 2026). Google first held Kyber back from Android in 2024 because of latency on slower links; Chrome 131 enabled ML-KEM on Android per the Chromium Q4 2024 security update. Net-stack feature flag had no Android carve-out (Chromium commit 9a5d0ec, April 30, 2025).
  [Source, vendor docs](https://www.chromium.org/Home/chromium-security/quarterly-updates/) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)

### Chromium (open-source project)

- **TLS · ML-KEM-768, X25519MLKEM768, X25519Kyber768**. Models: Chromium upstream and Chromium-based builds using BoringSSL. From Chromium 131. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: For Chromium-based browsers or Linux distro Chromium packages, confirm the build is version 131 or later and that the vendor tracks Chromium security updates.
  Vendor's wording: X25519MLKEM768 (TLS codepoint 0x11EC, ML-KEM-768 + X25519 hybrid) in TLS 1.3 and QUIC; predecessor X25519Kyber768Draft00 (0x6399) removed in 131
  Notes: First ML-KEM hybrid release: Chrome/Chromium 131, on by default. First Kyber-draft hybrid: behind a flag/Finch from 116, default on desktop in 124 (chromestatus). April 30, 2025 commit removed the kPostQuantumKyber and kUseMLKEM feature flags (both were FEATURE\_ENABLED\_BY\_DEFAULT); admin policy was left for later removal. Other Chromium-based browsers and distro Chromium packages ship on their own cadence; verify each vendor separately.
  [Source, vendor docs](https://chromium.googlesource.com/chromium/src/+/9a5d0ecc11a07046ffe9cd376a8acef3db56117c) · [Announcement](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1) · [KB or guide](https://chromestatus.com/feature/5257822742249472)

### Chrome desktop (certificate verification)

- **TLS · ML-DSA**. Models: ML-DSA X.509 certificates in private PKI hierarchies. From Chrome 150. Default not stated. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Enterprises running private CAs can test ML-DSA certificates in Chrome 150 or later; public websites should not expect ML-DSA certificates to be trusted.
  **Claim check:** Google's February 27, 2026 blog post does not name ML-DSA; the version (Chrome 150) comes only from the root program FAQ.
  Vendor's wording: ML-DSA signatures in X.509 certificates (parameter sets not stated)
  Notes: Chrome Root Program FAQ: 'Beginning in Chrome 150, Chrome supports ML-DSA in private PKI hierarchies, making it possible to test non-MTC post-quantum X.509 certificates locally or within enterprise environments.' Not for the public Chrome Root Store (Google has 'no immediate plan to add traditional X.509 certificates containing post-quantum cryptography' to it). Whether a flag or policy is needed was not stated. This is authentication only, not key exchange. Chrome 150 stable date June 30, 2026.
  [Source, vendor docs](https://googlechrome.github.io/chromerootprogram/cqrp/faq/) · [Announcement](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/)

## Planned or in preview

### Chrome Enterprise policy

- **Other**. Models: WebRtcPostQuantumKeyAgreement (Chrome, ChromeOS). From Chrome 140. Preview. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Test WebRTC/DTLS paths (video, STUN/TURN, SBCs) on Chrome 140 or later; ask the vendor for fixes if DTLS breaks on larger handshake messages.
  Vendor's wording: Post-quantum key agreement for WebRTC DTLS (specific group not named in the policy text)
  Notes: Policy supported\_on chrome.\*:140- and chrome\_os:140-; 'If not set, the value would be set by the default rollout process'; 'a temporary measure and will be removed after some milestones'. A third-party Japanese summary of Chrome enterprise notes says removal in Chrome 152 (https://helentech.jp/news-chrome-147-release-notes-for-admin/); not confirmed from a Google page. Default WebRTC rollout state not verified.
  [Source, vendor docs](https://chromium.googlesource.com/chromium/src/+/main/components/policy/resources/templates/policy_definitions/WebRtc/WebRtcPostQuantumKeyAgreement.yaml)

### Chrome desktop (certificate verification)

- **TLS**. Models: Merkle Tree Certificates (MTC) and Chrome Quantum-resistant Root Store. From Chrome 152 (testing root store, flags verify-mtcs and test-root-store). Preview (February 27, 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Nothing to deploy for production; watch Phase 2/3 dates and keep Chrome current, plan for certificate issuance through MTC-capable CAs after 2027.
  **Claim check:** Google's roadmap uses 'quantum-safe HTTPS' language; Phase 1 connections still depend on a classical X.509 certificate and nothing is production-trusted until 2027 at the earliest.
  Vendor's wording: Merkle Tree Certificates (IETF PLANTS draft); signature algorithms for cosigners not verified
  Notes: Phase 1 underway (Cloudflare feasibility study, MTC connections backed by a classical X.509 cert); Phase 2 target Q1 2027 (public MTC logs bootstrapped by CT log operators); Phase 3 target Q3 2027 (Chrome Quantum-resistant Root Store, MTC-only, optional downgrade protection). Testing store is 'not trusted for production use'; follows draft-ietf-plants-merkle-tree-certs-07. ML-DSA is not supported in the CQRS (FAQ). Dates are targets and may move.
  [Source, vendor docs](https://googlechrome.github.io/chromerootprogram/cqrp/testing/) · [Announcement](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/) · [KB or guide](https://googlechrome.github.io/chromerootprogram/cqrp/faq/)

### Chromium security roadmap

- **TLS · ML-DSA**. Models: Post-Quantum HTTPS Authentication Roadmap (staged plan). From not applicable (outline). Announced (February 27, 2026). FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: none announced.
  What to do: No action now; inventory certificates and TLS endpoints that would need PQ-capable authentication later.
  Vendor's wording: ML-DSA for TLS keys (draft-ietf-tls-mldsa); MTC for PQ CAs; Alternate Certificate Issuer extension
  Notes: Four stages: add PQ options, opt-in sites (HRPQ header), require PQ PKI, require PQ TLS keys (far future). Page states no target dates and calls it a rough outline; 'Chromium is already working to add support for PQ authentication in TLS.'
  [Source, vendor announcement](https://www.chromium.org/Home/chromium-security/post-quantum-auth-roadmap/)

### Chrome desktop and Android (web platform API)

- **Other · ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Web Crypto API: ML-KEM-768/1024, ML-DSA-44/65/87, X-Wing. From Chrome 155 (chromestatus target milestone). Announced. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Web developers can check Chrome 155 or later for the API; no admin action.
  Vendor's wording: ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87, ChaCha20-Poly1305, X-Wing in the Web Crypto API for websites
  Notes: Chromestatus entry 'Algorithm Updates in WebCrypto' lists desktop and Android milestone 155 but its status field still reads 'Proposed'; whether it shipped in Chrome 155 to 159 was not verified. This is a developer API, not browser TLS.
  [Source, vendor docs](https://chromestatus.com/feature/5198951632470016)

## Can't be upgraded

- **Chrome desktop (Windows 7, Windows 8/8.1, Windows Server 2012, Windows Server 2012 R2)**: End of life; will not get TLS. Upgrade the OS to Windows 10 or later (Windows Server 2016 or later) and then run Chrome 131 or later. [Source, vendor docs](https://support.google.com/chrome/a/answer/7100626)
- **Chrome desktop (macOS 12 Monterey and older)**: End of life; will not get TLS. Upgrade Macs to macOS 13 or later (Apple hardware that cannot run it needs replacement) before relying on Chrome for PQ and security updates. [Source, vendor docs](https://support.google.com/chrome/answer/95346) · [KB or guide](https://support.google.com/chrome/a/answer/7100626)
- **Chrome for Android (Android 9 and older)**: End of life; will not get TLS. Replace or upgrade Android devices that cannot run Android 10 or later. [Source, vendor docs](https://support.google.com/chrome/a/answer/7100626)
- **Chrome browser on ChromeOS (ChromeOS devices past Auto Update Expiration (AUE))**: End of life; will not get TLS. Check Auto Update Expiration for each Chromebook model and replace devices that expire before PQ and security needs are met. [Source, vendor docs](https://support.google.com/chrome/a/answer/6220366)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Chrome for iOS (iPhone/iPad)**: Google publishes no Chrome-for-iOS statement for PQ key exchange (chromestatus feature 5257822742249472 shows desktop 124 only; Chromium Q4 2024 update lists Windows, Mac, Linux, ChromeOS, Android; iOS not listed). Apple states iOS 26/iPadOS 26 TLS connections advertise X25519MLKEM768 by default for URLSession/Network APIs (https://support.apple.com/en-us/122756); whether Chrome iOS page loads inherit that was not verifiable from a Google source. [Source, vendor docs](https://chromestatus.com/feature/5257822742249472)
- **Chrome desktop (X25519Kyber768Draft00 (retired))**: Older release: the gear can update in place to a release with PQC. Enabled by default on all desktop Chrome platforms in Chrome 124, not on Android at that time. Chrome 131 and later stop offering 0x6399 and offer 0x11EC instead; Chrome does not offer both (Google Security Blog, September 13, 2024). Servers that only implement the Kyber draft get classical key exchange from Chrome 131+. Key exchange: not post-quantum ready. Claim check: Google's Chrome 124 feature text calls Kyber768 'based on a NIST standard (ML-KEM)'; the draft is not wire-compatible with final ML-KEM. [Source, vendor docs](https://blog.google/chromium/advancing-our-amazing-bet-on-asymmetric/) · [KB or guide](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html?m=1)
- **Chrome Enterprise policy (PostQuantumKeyAgreementEnabled (Windows, macOS, Linux, ChromeOS, Android))**: The vendor says the PostQuantumKeyAgreementEnabled policy is removed in Chrome 147, so post-quantum key exchange can no longer be turned off by policy. Policy definition marked deprecated with supported\_on chrome.\*, chrome\_os and android 116-146: 'a temporary measure and will be removed sometime after Chrome version 145'. Chromestatus rollout stage lists 'PostQuantumKeyAgreementEnabled enterprise policy will be removed' in Chrome 147. Chromium change 7596102 ('Remove (Device)PostQuantumKeyAgreementEnabled admin policy', uploaded February 20, 2026). A Japanese third-party summary of the Chrome 147 enterprise notes lists it as removed (https://helentech.jp/news-chrome-147-release-notes-for-admin/); Google's own 147 enterprise notes page is JavaScript-rendered and could not be read directly (https://support.google.com/chrome/a/answer/7679408). ChromeOS also had DevicePostQuantumKeyAgreementEnabled (ChromeOS 128-146, device policy; URL returned 503 on re-check so not linked). [Source, vendor docs](https://chromium.googlesource.com/chromium/src/+/main/components/policy/resources/templates/policy_definitions/Miscellaneous/PostQuantumKeyAgreementEnabled.yaml) · [Announcement](https://chromestatus.com/feature/5257822742249472) · [KB or guide](https://groups.google.com/a/chromium.org/g/net-reviews/c/rQGYcMx00y0)
- **Chrome PQ TLS middlebox compatibility (TLS inspection firewalls, proxies, load balancers)**: Google statements: Chrome 124 rollout 'revealed a number of previously-existing bugs in several TLS middlebox products' (https://blog.google/chromium/advancing-our-amazing-bet-on-asymmetric/); policy text says affected devices 'may disconnect in response to unrecognized options or the resulting larger messages... administrators should contact the vendor for a fix'. Chromium's 2019 CECPQ2 experiment page named Fortigate and possibly Palo Alto Networks devices (https://www.chromium.org/cecpq2/). Google publishes no current list of affected products or firmware fixed versions; the Chromium bug tracker thread for Fortinet could not be read without sign-in. [Source, vendor docs](https://chromium.googlesource.com/chromium/src/+/main/components/policy/resources/templates/policy_definitions/Miscellaneous/PostQuantumKeyAgreementEnabled.yaml) · [Announcement](https://blog.google/chromium/advancing-our-amazing-bet-on-asymmetric/) · [KB or guide](https://www.chromium.org/cecpq2/)
