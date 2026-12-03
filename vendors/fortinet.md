# Fortinet

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/fortinet.csv](../data/vendors/fortinet.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### FortiGate / FortiOS

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, HQC, BIKE**. Models: FortiGate models on the FortiOS 7.6 supported-model list (see not-supported rows for models that cannot run 7.6). From 7.6.1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to FortiOS 7.6.1 or later, use IKEv2, and set an ML-KEM group in addke1 (ML-KEM-768 interoperates with other vendors) in the phase1-interface and phase2-interface on both tunnel ends.
  **Claim check:** The solution brief says DH combined with PQC is the default, but the guide shows no PQC key exchange happens until addke groups are configured.
  Vendor's wording: ML-KEM-512; ML-KEM-768; ML-KEM-1024 (FIPS 203); the page also lists BIKE, HQC and FRODO as accepted KEMs
  Notes: Hybrid key exchange per RFC 9370 and RFC 9242: classic DH plus up to three KE groups in each of up to seven additional rounds (addke1 to addke7). Requires IKEv2. The page calls the ML-KEM groups FIPS 203 compliant but does not cite a CMVP certificate. BIKE, HQC and FRODO are not NIST-standardized; Fortinet brief says only ML-KEM works for multivendor peers. Models absent from the FortiOS 7.6 supported-model list cannot run this release; see the not-supported rows. Implementation and performance: the FortiOS 8.0.3 guide says the FortiGate CPU applies ML-KEM during IKE and the added work "can reduce aggregate tunnel setup and rekey rates"; the 7.6 press release says "no performance impact". No throughput or connections-per-second figure is published on the cited pages.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.0/new-features/229631/enhancing-security-with-post-quantum-cryptography-for-ipsec-key-exchange-7-6-1) · [Announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2025/fortinet-advances-quantum-safe-security-to-guard-against-emerging-quantum-threats) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.1/administration-guide/229631)
- **IPsec / IKEv2 · ML-KEM, QKD**. Models: FortiGate (all models running FortiOS; sources list no per-model support). From 7.6.3. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to FortiOS 7.6.3 or later and set qkd-hybrid with a qkd-profile plus an addke ML-KEM group on the IPsec phase1-interface if you operate a QKD server.
  Vendor's wording: QKD (ETSI GS QKD 014) combined with ML-KEM and Diffie-Hellman
  Notes: Hybrid of QKD keys, PQC KEM and DH in one IKE SA; set qkd-hybrid to allow or require on the phase1-interface. Needs an external QKD server. QKD itself is not a PQC algorithm. Implementation: the ML-KEM part runs on the CPU per the NP-processor page; QKD keys come from an external server.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.0/new-features/249519/support-quantum-key-distribution-and-post-quantum-cryptography-7-6-3) · [Announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2025/fortinet-advances-quantum-safe-security-to-guard-against-emerging-quantum-threats) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.3/administration-guide/249519)
- **IPsec / IKEv2 · ML-DSA-65, SLH-DSA**. Models: FortiGate (all models running FortiOS; sources list no per-model support). From 8.0.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to FortiOS 8.0.0 or later, import ML-DSA or SLH-DSA certificates, and set authmethod signature with digital-signature-auth enable in the IPsec phase1-interface on both ends.
  Vendor's wording: ML-DSA (FIPS 204; example ml-dsa-65); SLH-DSA (FIPS 205; example SLH-DSA-SHA2-128f)
  Notes: IKEv2 signature authentication per RFC 7427 with certificates that carry PQC public keys. Needs a PQC-signed CA and peer certificates imported on both FortiGates. FortiOS 8.0 new-features change log shows this item added on 2026-05-15. FIPS mode behavior is not described on the page. Signature algorithm, not a key exchange. Implementation: the NP-processor page says the FortiGate CPU applies ML-DSA during IKE tunnel setup.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/new-features/316673/signature-authentication-for-vpns-using-post-quantum-cryptography) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/316673/signature-authentication-for-vpns-using-post-quantum-cryptography)
- **IPsec / IKEv2 · PPK**. Models: FortiGate (all models running FortiOS; sources list no per-model support). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Set ppk, ppk-secret and ppk-identity in the IPsec phase1-interface on both FortiGates (or FortiClient 8.0 and later through the EMS profile), using the FortiOS 8.0.3 administration guide page.
  **Claim check:** The page title and text present PPK as post-quantum protection, but PPK mixes a manually shared secret into IKEv2 and uses no PQC KEM, so it is not post-quantum key exchange.
  Vendor's wording: RFC 8784 Post-Quantum Preshared Key (PPK)
  Notes: Symmetric preshared secret mixed into IKEv2 key derivation; not a KEM or signature algorithm. Page is in the FortiOS 8.0.3 guide; the page does not state the FortiOS release that introduced PPK. FortiClient 8.0 and later can also use PPK with a FortiGate. Not a KEM: RFC 8784 mixes a preshared secret into key derivation.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/527690/post-quantum-preshared-key-support)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP384r1MLKEM1024**. Models: FortiGate Agentless VPN (replaces SSL VPN tunnel mode). From 7.6.5. Default not stated. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to FortiOS 7.6.5 or later and add ML-KEM or hybrid groups to tls-groups under config vpn ssl settings; do not use FIPS-CC mode if you need these groups.
  **Claim check:** Fortinet's brief cites FIPS 204/205 for agentless VPN, but this guide says PQC groups are unavailable in FIPS-CC mode pending FIPS 140-3 approval.
  Vendor's wording: ML-KEM512; ML-KEM768; ML-KEM1024; hybrids such as P-384-MLKEM1024 and X25519-MLKEM768
  Notes: Set with config vpn ssl settings, set tls-groups; OpenSSL upgraded to 3.5. Page says PQC groups are unavailable in FIPS-CC mode pending FIPS 140-3 approval. In FIPS mode the page adds ML-KEM, ML-DSA and SLH-DSA known answer tests. The user browser must also support the PQC groups. Default value of tls-groups is not stated on the page. Implementation: vendor names the OpenSSL library (not crypto hardware) as the PQC implementation; the page does not mention hardware offload of the KEM.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.0/new-features/43632/post-quantum-cryptography-for-agentless-vpn-7-6-5) · [Announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2026/fortinet-introduces-fortios-8-expand-secure-networking-with-secure-ai-controls-fabric-based-ai-agents-flexible-sase-and-simplified-sdwan) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.5/administration-guide/43632)
- **Management plane · X25519MLKEM768, ML-DSA-65**. Models: FortiGate administrative HTTPS (GUI) interface. From 7.6.5. On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to FortiOS 7.6.5 or later and use a browser that offers X25519MLKEM768; no FortiGate configuration is needed, but FIPS-CC mode disables the PQC groups.
  **Claim check:** Fortinet's brief says management access is protected with FIPS 204/205-compliant signatures, but the guide says PQC groups are unavailable in FIPS-CC mode pending FIPS 140-3 approval.
  Vendor's wording: X25519MLKEM768 (hybrid key exchange); ML-DSA-65 server authentication
  Notes: Negotiated automatically when the admin browser supports it; no CLI option selects TLS groups for the admin GUI. Page says PQC groups are unavailable in FIPS-CC mode pending FIPS 140-3 approval. Classical fallback for clients without PQC. Implementation: vendor names the OpenSSL library (not crypto hardware) as the PQC implementation; the page does not mention hardware offload of the KEM.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.0/new-features/980825/enhanced-https-management-security-with-post-quantum-tls-algorithms-7-6-5) · [Announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2026/fortinet-introduces-fortios-8-expand-secure-networking-with-secure-ai-controls-fabric-based-ai-agents-flexible-sase-and-simplified-sdwan) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/980825/https-management-and-post-quantum-tls-algorithms)
- **SSH · mlkem768x25519-sha256**. Models: FortiGate administrative SSH. From 8.0.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade to FortiOS 8.0.0 or later and confirm mlkem768x25519-sha256 appears in ssh-kex-algo under config system ssh-config; use an SSH client that supports it.
  Notes: Listed as a value of ssh-kex-algo in the FortiOS 8.0.0 CLI reference and absent from the 7.6.5 CLI reference page. The default-value list in the extracted page text includes it; the page layout was flattened so the default state is inferred, not quoted. No narrative PQC page for FortiGate SSH was found.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/cli-reference/207795941/config-system-ssh-config)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiGate SSL deep inspection, flow mode. From 7.6.5. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade to FortiOS 7.6.5 or later (with the updated IPS Engine) so clients can reach servers that use X25519MLKEM768 through a flow-mode deep-inspection policy.
  Vendor's wording: X25519MLKEM768 (hybrid); diagnostic output also lists mlkem512, mlkem768, mlkem1024, secp256r1mlkem768, secp384r1mlkem1024
  Notes: Lets deep inspection pass TLS 1.3 hybrid PQC key exchange to PQC-capable servers; needs the updated IPS Engine. Page does not state a default or FIPS behavior.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.0/new-features/90507/hybrid-post-quantum-cryptography-in-ssl-deep-inspection-in-flow-mode-7-6-5)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiGate SSL deep inspection, proxy mode. From 8.0.0. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade to FortiOS 8.0.0 or later and use a proxy-mode deep-inspection policy; SIP over TLS and the FortiGuard urlfilter connection are not covered.
  Vendor's wording: Hybrid: X25519MLKEM768 (0x11EC), SecP256r1MLKEM768 (0x11EB), SecP384r1MLKEM1024 (0x11ED); pure: MLKEM512, MLKEM768, MLKEM1024
  Notes: Covers DNS over TLS, HTTPS, POP3, IMAPS and SMTPS, also in virtual-server and explicit-proxy modes. SIP over TLS and the urlfilter TLS connection to FortiGuard do not yet support hybrid+ML-KEM. The page lists code point 0x1302 for all three pure ML-KEM groups, which looks like a documentation error.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/new-features/771310/support-for-hybrid-pqc-ssl-deep-inspection-in-proxy-mode) · [Announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2026/fortinet-introduces-fortios-8-expand-secure-networking-with-secure-ai-controls-fabric-based-ai-agents-flexible-sase-and-simplified-sdwan) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/771310/post-quantum-cryptography-support-in-ssl-deep-inspection)
- **TLS**. Models: FortiGate SSL deep inspection, proxy mode (PQC to classical translation). From 8.0.1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: software update.
  What to do: Upgrade to FortiOS 8.0.1 or later and set tls-handshake-mode dual in the ssl-ssh-profile if clients and servers differ in PQC support.
  Vendor's wording: PQC and hybrid TLS key exchange translated to and from classical key exchange (tls-handshake-mode sync or dual)
  Notes: In dual mode the client-to-proxy and proxy-to-server legs negotiate version, key exchange and signature algorithm independently. Set per ssl-ssh-profile.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/new-features/338552/support-pqc-classical-tls-key-exchange-translation-in-proxy-mode-ssl-deep-inspection-8-0-1) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/338552/pqc-classical-tls-key-exchange-translation-support-in-proxy-mode-ssl-deep-inspection)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: FortiGate SSL deep inspection, flow mode (PQC signatures). From 8.0.1. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: software update.
  What to do: Upgrade to FortiOS 8.0.1 or later so flow-mode deep inspection can pass TLS 1.3 connections that use ML-DSA-44, ML-DSA-65 or ML-DSA-87 authentication.
  Vendor's wording: ML-DSA-44; ML-DSA-65; ML-DSA-87
  Notes: Lets flow-mode deep inspection handle TLS 1.3 connections that authenticate with ML-DSA. Tested in the doc with an Open Quantum Safe curl client. Signature authentication only (ML-DSA); no key exchange.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/new-features/702800/post-quantum-tls-authentication-support-for-deep-inspection-in-flow-mode-8-0-1) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/771310/post-quantum-cryptography-support-in-ssl-deep-inspection)
- **IPsec / IKEv2 · ML-KEM, ML-DSA**. Models: FortiGate with NP7, NP7Lite (SOC5), NP6, NP6XLite (SOC4), NP6Lite (SOC3) processors; NP7; NP7Lite (SOC5); NP6; NP6XLite (SOC4); NP6Lite (SOC3). FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: On FortiGates with NP7, NP7Lite (SOC5), NP6, NP6XLite (SOC4) or NP6Lite (SOC3) no hardware change is needed for IPsec PQC; expect slower tunnel setup and rekey while traffic throughput stays offloaded.
  **Claim check:** The solution brief says applying quantum-safe protection has minimal to no impact on throughput or latency, but the guide says the CPU runs ML-KEM and ML-DSA during IKE and that tunnel setup and rekey performance can drop; only bulk ESP is offloaded.
  Vendor's wording: ML-KEM; ML-DSA (IKE tunnel setup)
  Notes: ML-KEM and ML-DSA run on the FortiGate CPU during IKE; bulk ESP encryption stays offloaded on the listed NP processors. Tunnel setup and rekey rates can drop. Specific FortiGate models and part numbers are not listed on the page. Vendor statements, no figures: brief says "minimal to no impact on network throughput or latency"; guide says "per-negotiation delay that can reduce tunnel setup and rekey performance". A third-party sponsored article (Security Boulevard, May 27, 2026) says "roughly a 10% degradation in the initial tunnel setup rate" and that the math "must run entirely in software"; the page does not attribute these to Fortinet.
  [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/hardware-acceleration/935130/post-quantum-readiness-and-np-processors) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/482471/post-quantum-readiness)
- **Other · ML-DSA**. Models: FortiOS 8.0 quantum-safe release statement. From 8.0. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: software update.
  What to do: Plan upgrades to FortiOS 8.0 or later for the widest PQC coverage; see the individual FortiGate rows for each feature.
  **Claim check:** The press release says ML-DSA is used for "authentication and key establishment", but ML-DSA is a signature algorithm and does not establish session keys.
  Vendor's wording: ML-DSA; hybrid key exchange; PQC certificates
  Notes: Fortinet press release announcing FortiOS 8.0 at Accelerate 2026; it states quantum-safe controls for management access, agentless VPN and SSL deep inspection. Detail rows cite the documentation.
  [Source, vendor announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2026/fortinet-introduces-fortios-8-expand-secure-networking-with-secure-ai-controls-fabric-based-ai-agents-flexible-sase-and-simplified-sdwan) · [KB or guide](https://docs.fortinet.com/document/fortigate/8.0.0/best-practices/38653/quantum-cryptography)

### FortiManager

- **Management plane · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiManager (hardware and VM). From 8.0.0. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade FortiManager to 8.0.0 or later and use a browser or API client that offers a hybrid ML-KEM group.
  Vendor's wording: ML-KEM-512; ML-KEM-768; ML-KEM-1024; X25519MLKEM768; X448MLKEM1024; SecP256r1MLKEM768; SecP384r1MLKEM1024
  Notes: HTTPS (GUI and REST API) from 8.0.0. Uses OpenSSL 3.5.x with TLS 1.3. PQC is negotiated only when the peer also supports it. Implementation: vendor names OpenSSL 3.5.5 on FortiManager; the page does not mention hardware offload.
  [Source, vendor docs](https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide/986359/post-quantum-cryptography-pqc)
- **Management plane · hybrid-ML-KEM**. Models: FortiManager (hardware and VM). From 8.0.1. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade FortiManager to 8.0.1 or later; managed FortiGates, external LDAP or TACACS+ servers and peers must also support PQC groups.
  Vendor's wording: Hybrid ML-KEM groups over TLS 1.3 for FGFM, LDAPS, TACACS+, OFTP and HA sync; PQC key exchange for RADIUS when the server supports it
  Notes: Introduced in 8.0.1 per the page table. LDAP and TACACS+ servers must also advertise PQC for a quantum-safe session. Implementation: vendor names an OpenSSL 3.5.x TLS stack; the page does not mention hardware offload.
  [Source, vendor docs](https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide/986359/post-quantum-cryptography-pqc)
- **SSH**. Models: FortiManager (hardware and VM). From 8.0.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Upgrade FortiManager to 8.0.1 or later; ask Fortinet or check the CLI for which SSH key exchange algorithm is offered.
  Vendor's wording: Post-quantum SSH key exchange (algorithm name not given on the page)
  Notes: Page says the SSH server key exchange can use post-quantum methods but does not name the algorithm.
  [Source, vendor docs](https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide/986359/post-quantum-cryptography-pqc)

### FortiClient / FortiClient EMS

- **VPN client · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: FortiClient (Windows, macOS, Linux, mobile). From 8.0.1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Deploy FortiClient 8.0.1 or later with an EMS profile that sets PQC KE groups, and set matching addke groups on the FortiGate dialup phase1-interface.
  **Claim check:** The brief lists FortiClient 8.0 PQC support, but the FortiClient guide adds ML-KEM in 8.0.1 and only for IKEv2 IPsec.
  Vendor's wording: ML-KEM-512; ML-KEM-768; ML-KEM-1024 as additional key exchange (ADDKE1 to ADDKE7) in IKEv2 IPsec
  Notes: Configured in the FortiClient EMS Endpoint Profile under Remote Access, IPsec VPN; the FortiGate must also have matching addke settings. Fortinet brief calls this FortiClient 8.0 PQC support and also mentions FortiEndpoint. No PQC statement found for FortiClient SSL VPN.
  [Source, vendor docs](https://docs.fortinet.com/document/forticlient/8.0.0/new-features/286265/post-quantum-cryptography-pqc-support-8-0-1)
- **VPN client · PPK**. Models: FortiClient (Windows, macOS, Linux, mobile). From 8.0.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Deploy FortiClient 8.0 or later, set ppk\_mode to 2 with ppk\_secret and ppk\_identity in the EMS profile, and enable ppk on the FortiGate phase1-interface.
  **Claim check:** The page presents PPK as quantum protection, but PPK mixes a manually shared secret into IKEv2 and uses no PQC KEM, so it is not post-quantum key exchange.
  Vendor's wording: RFC 8784 Post-Quantum Preshared Key (PPK)
  Notes: Set through EMS XML options ppk\_mode, ppk\_secret and ppk\_identity; FortiGate must set matching ppk values. Not a KEM: RFC 8784 mixes a preshared secret into key derivation.
  [Source, vendor docs](https://docs.fortinet.com/document/forticlient/8.0.0/new-features/621449/post-quantum-preshared-key-ppk-support)

### FortiWeb

- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiWeb (hardware and VM). From 8.0.3. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade FortiWeb to 8.0.3 or later, enable TLS 1.3, then set tls-pqc-support enable and tls-pqc-groups in the server policy and server pool.
  Vendor's wording: mlkem512; mlkem768; mlkem1024; secp256r1mlkem768; secp384r1mlkem1024; x25519mlkem768
  Notes: TLS 1.3 only, through OpenSSL 3.5. Set tls-pqc-support enable and tls-pqc-groups on the server policy (client side) and server pool (server side). Hardware models are not listed. Implementation: vendor names the OpenSSL 3.5 integration; the page does not mention hardware offload.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiweb/8.0.8/administration-guide/426552/post-quantum-cryptography-pqc-support-8-0-3)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: FortiWeb (hardware and VM). From 8.0.3. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade FortiWeb to 8.0.7 or later to import an ML-DSA certificate in the GUI (8.0.3 or later to select it in the CLI) and add it to a multi-certificate object.
  Vendor's wording: ML-DSA-44; ML-DSA-65; ML-DSA-87 (mldsa44, mldsa65, mldsa87)
  Notes: ML-DSA certificates selectable in the CLI from 8.0.3; GUI and multi-certificate objects from 8.0.7. SLH-DSA is not supported. ML-DSA certificates do not enable PQC key exchange by themselves. Signature algorithm, not a key exchange. Implementation: vendor names the OpenSSL 3.5 integration.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiweb/8.0.8/administration-guide/615973/expanded-ml-dsa-certificate-support-8-0-7)

### FortiADC

- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiADC (hardware and VM). From 8.0.3. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade FortiADC to 8.0.3 or later and add ML-KEM groups to the client SSL profile and real server SSL profile; on models with an SSL card also enable hardware-ssl-load-provider and expect lower SSL performance.
  Vendor's wording: mlkem512; mlkem768; mlkem1024; secp256r1mlkem768; secp384r1mlkem1024; x25519mlkem768
  Notes: Selected in client SSL and real server SSL profiles (supported-groups-sigalg-security-level and supported-groups). On platforms with an SSL card the hardware-ssl-load-provider option is needed for x25519mlkem768, and the page says it may significantly decrease SSL performance. SSL-card models are not named on the page. Performance wording on the page, no figures: "Enabling this option may lead to a significant decrease in overall SSL performance" (hardware-ssl-load-provider on platforms with an SSL card). The page does not say whether ML-KEM executes on the SSL card.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiadc/8.0.0/new-features/795226/tls-1-3-hardening-and-post-quantum-cryptography-support-8-0-3)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: FortiADC (hardware and VM). From 8.0.3. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: software update.
  What to do: Upgrade FortiADC to 8.0.3 or later and select mldsa44, mldsa65 or mldsa87 in the sigalgs setting of the SSL profile.
  Vendor's wording: ML-DSA-44; ML-DSA-65; ML-DSA-87 (mldsa44, mldsa65, mldsa87)
  Notes: Available for TLS authentication through the sigalgs setting in SSL profiles. Signature algorithm, not a key exchange.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiadc/8.0.0/new-features/795226/tls-1-3-hardening-and-post-quantum-cryptography-support-8-0-3)

### FortiProxy

- **TLS · X25519MLKEM768**. Models: FortiProxy 7.4 (FPX hardware and VM). From 7.4.14. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade FortiProxy 7.4 to 7.4.14 or later to inspect TLS 1.3 traffic that uses X25519MLKEM768.
  Vendor's wording: X25519MLKEM768 (hybrid) in TLS 1.3 SSL deep inspection
  Notes: Release note states TLS 1.3 PQC support in SSL deep inspection; further algorithm detail is on a linked page that was not read.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiproxy/7.4.14/release-notes/987706)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: FortiProxy 7.6 (FPX hardware and VM). From 7.6.7. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade FortiProxy 7.6 to 7.6.7 or later to inspect TLS 1.3 traffic that uses hybrid or pure ML-KEM key exchange.
  Vendor's wording: Hybrid: X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024; pure: MLKEM512, MLKEM768, MLKEM1024
  Notes: FortiProxy 7.6.7 release notes list PQC support as new; the 7.6.0, 7.6.5 and 7.6.6 release notes pages showed no PQC item. Covers DNS over TLS, HTTPS, POP3, IMAPS and SMTPS in deep inspection.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiproxy/7.6.7/administration-guide/771310/post-quantum-cryptography-support-in-ssl-deep-inspection)

### FortiAuthenticator

- **TLS · ML-KEM, ML-DSA, SLH-DSA**. Models: FortiAuthenticator (hardware and VM). From 8.0.4. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Upgrade FortiAuthenticator to 8.0.4 or later; the peer service must also support PQC.
  **Claim check:** The page says FortiAuthenticator supports PQC for eight services without saying which use ML-KEM key exchange and which use only signatures.
  Vendor's wording: ML-KEM (FIPS 203); ML-DSA (FIPS 204); SLH-DSA (FIPS 205)
  Notes: Covers FortiAuthenticator as secure LDAP client, LDAP authentication proxy, secure SMTP client, SMS gateway client over HTTPS, RADIUS EAP server, SCIM server and HTTPS server. The page does not say whether key exchange is hybrid. Release notes 8.0.4 introduce the feature; hardware models include FortiAuthenticator 300G and 800G but PQC is not tied to them.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiauthenticator/8.0.4/administration-guide/523585/post-quantum-cryptography)
- **SSH**. Models: FortiAuthenticator (hardware and VM). From 8.0.4. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Upgrade FortiAuthenticator to 8.0.4 or later and use an SSH client that supports PQC key exchange.
  Vendor's wording: Post-quantum SSH key exchange (algorithm name not given on the page)
  Notes: SSH server is listed as a PQC-supported service; algorithm is not named.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiauthenticator/8.0.4/administration-guide/523585/post-quantum-cryptography)

### FortiSandbox

- **TLS · hybrid-ML-KEM**. Models: FortiSandbox (hardware and VM). From 5.2. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run FortiSandbox 5.2 or later and enable TLS 1.3 for network communications; certificate authentication remains RSA-2048.
  **Claim check:** The appendix says PQC readiness and a PQC-safe GUI connection, but the page states authentication stays on RSA-2048 certificates and HA (ITP) traffic can fall back to plaintext.
  Vendor's wording: ML-KEM hybrid key agreement (TLS 1.3)
  Notes: Requires TLS 1.3 on the FortiSandbox. Certificate authentication still uses RSA-2048; the page says hardware requirements for future PQC signature algorithms are still being evaluated. HA (ITP) traffic can fall back to plaintext. Implementation: vendor names OpenSSL 3.6.1; the page does not mention hardware offload. The page says performance impact is currently unknown.
  [Source, vendor docs](https://docs.fortinet.com/document/fortisandbox/5.2.2/administration-guide/599529/appendix-j-post-quantum-cryptography-readiness-for-fortisandbox)

### FortiExtender

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: FortiExtender (standalone mode). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Use FortiExtender 8.0.1 or later in standalone mode and follow the Using Post-Quantum Cryptography for IPsec key exchange page to set ML-KEM on both FortiExtender and FortiGate.
  Vendor's wording: ML-KEM-512; ML-KEM-768; ML-KEM-1024
  Notes: Page is in the FortiExtender 8.0.1 standalone administration guide; the release that introduced it is not stated. Site-to-site IPsec between a FortiExtender and a FortiGate, hybrid key exchange per RFC 9370.
  [Source, vendor docs](https://docs.fortinet.com/document/fortiextender/8.0.1/admin-guide-standalone/286857/using-post-quantum-cryptography-for-ipsec-key-exchange)

## Planned or in preview

### FortiSASE

- **Other · ML-DSA**. Models: FortiSASE (cloud service). Announced (March 10, 2026). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: not stated.
  What to do: Fortinet states quantum-safe SASE capabilities in the FortiOS 8.0 release but no FortiSASE feature document was found; ask Fortinet which FortiSASE release delivers it.
  **Claim check:** The press release lists quantum-safe SASE capabilities delivered through Fortinet firewalls, but no FortiSASE release note or guide documents a PQC feature.
  Vendor's wording: PQC hybrid key exchange for SSL deep inspection; PQC certificates such as ML-DSA
  Notes: Fortinet press release for FortiOS 8.0 describes quantum-safe SASE capabilities delivered through Fortinet firewalls. No FortiSASE-specific release note or admin guide entry for PQC was found (checked FortiSASE feature release notes and the 7.4 release notes PDF).
  [Source, vendor announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2026/fortinet-introduces-fortios-8-expand-secure-networking-with-secure-ai-controls-fabric-based-ai-agents-flexible-sase-and-simplified-sdwan)

### FortiSwitch

- **Management plane**. Models: FortiSwitch (FortiSwitchOS). Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Fortinet only shows FortiLink + PQC in a diagram; no FortiSwitchOS PQC feature is documented, so ask Fortinet before relying on it.
  **Claim check:** The brief diagram labels FortiLink + PQC as if available, but the FortiSwitchOS 8.0.1 release notes document no PQC feature.
  Notes: The 2026 Fortinet solution brief figure labels the FortiGate-to-FortiSwitch link as FortiLink + PQC, with no text or version. FortiSwitchOS 8.0.1 release notes contain no PQC item.
  [Source, vendor docs](https://www.fortinet.com/content/dam/fortinet/assets/solution-guides/sb_quantum-threats.pdf)

### FortiAP

- **Other**. Models: FortiAP / FortiWiFi (CAPWAP). Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Fortinet only shows CAPWAP + PQC in a diagram; no FortiAP PQC feature is documented, so ask Fortinet before relying on it.
  **Claim check:** The brief diagram labels CAPWAP + PQC as if available, but the FortiAP 8.0.1 release notes document no PQC feature.
  Notes: The 2026 Fortinet solution brief figure labels the FortiGate-to-FortiAP link as CAPWAP + PQC, with no text or version. FortiAP 8.0.1 release notes contain no PQC item.
  [Source, vendor docs](https://www.fortinet.com/content/dam/fortinet/assets/solution-guides/sb_quantum-threats.pdf)

## Can't be upgraded

- **FortiGate / FortiOS (FG-60E, FG-60E-DSL, FG-60E-DSLJ, FG-60E-POE, FG-61E, FWF-60E, FWF-60E-DSL, FWF-60E-DSLJ, FWF-61E)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.4.13, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models) · [KB or guide](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178)
- **FortiGate / FortiOS (FG-80E, FG-80E-POE, FG-81E, FG-81E-POE)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.4.13, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models) · [KB or guide](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178)
- **FortiGate / FortiOS (FG-90E, FG-91E)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.4.13, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models) · [KB or guide](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178)
- **FortiGate / FortiOS (FG-140E, FG-140E-POE)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.4.13, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models) · [KB or guide](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178)
- **FortiGate / FortiOS (FG-3000D, FG-3100D, FG-3200D, FG-3700D, FG-5001E, FG-5001E1)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. Stay on the latest FortiOS 7.6 release for IPsec ML-KEM; the FortiOS 8.0 PQC features (ML-DSA IKEv2 authentication, SSH ML-KEM, proxy-mode PQC deep inspection) need a model on the 8.0.3 list. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/fortios-release-notes/760203/introduction-and-supported-models) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FGT-40F/FWF-40F, FGT-50G/FWF-50G, FGT-60F/FWF-60F, FGT-61F/FWF-61F, FGR-60F (2 GB versions only), FGT-70G/FWF-70G, FGT-90G, FGT-91G, and variants (2 GB RAM models))**: Not supported, per the vendor's own documentation. Newer hardware is needed. Agentless VPN PQC is not available on these models; Fortinet suggests migrating remote access to IPsec Dialup VPN (see its SSL VPN to IPsec VPN Migration guide) and using the FortiOS IPsec ML-KEM settings. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/fortios-release-notes/877104/agentless-vpn-formerly-ssl-vpn-web-mode-not-supported-on-some-fortigate-series-models)
- **FortiGate / FortiOS (FortiGate 40F, 60F and 50G series and their variants (2 GB RAM models))**: Nothing public says this will get TLS; the sources point to newer hardware. Proxy-mode PQC deep inspection is not available on these 2 GB RAM models; use flow-mode deep inspection on FortiOS 7.6.5 or later for hybrid PQC key exchange. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/fortios-release-notes/768039/2-gb-ram-fortigate-models-no-longer-support-most-fortios-proxy-related-features)
- **FortiManager (FMG-400E)**: Not supported, per the vendor's own documentation. Newer hardware is needed. FMG-400E cannot run FortiManager 7.4.2 or later, so FortiManager PQC (8.0.0 or later) is not available; FMG-400G and FMG-410G are on the FortiManager 8.0.3 supported-model list. [Source, vendor docs](https://docs.fortinet.com/document/fortimanager/8.0.3/release-notes/810971/fortimanager-400e-support) · [KB or guide](https://docs.fortinet.com/document/fortimanager/8.0.3/release-notes/676521/supported-models)
- **FortiADC (FortiADC 200D, FortiADC 400D, FortiADC 700D, FortiADC 1500D, FortiADC 2000D, FortiADC 4000D)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These FortiADC D-series models cannot run FortiADC 8.0.3, so FortiADC PQC is not available; F-series and G-series models are on the 8.0.3 and 8.0.4 hardware lists. [Source, vendor docs](https://docs.fortinet.com/document/fortiadc/8.0.3/release-notes/583910/hardware-vm-cloud-platform-and-browser-support) · [KB or guide](https://docs.fortinet.com/document/fortiadc/7.0.5/release-notes/583910/hardware-vm-cloud-platform-and-browser-support)
- **FortiWeb (FortiWeb 100D)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. FortiWeb 100D cannot run FortiWeb 8.0.3, so FortiWeb PQC is not available; FortiWeb 100E and 100F are on the 8.0.3 supported-hardware list. [Source, vendor docs](https://docs.fortinet.com/document/fortiweb/8.0.3/release-notes/756870/product-integration-and-support) · [KB or guide](https://docs.fortinet.com/document/fortiweb/7.6.5/release-notes/756870/product-integration-and-support)
- **FortiAuthenticator (FortiAuthenticator 200E, FortiAuthenticator 400E, FortiAuthenticator 1000D, FortiAuthenticator 2000E, FortiAuthenticator 3000E)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. These FortiAuthenticator models cannot run 8.0.4, so FortiAuthenticator PQC is not available; the 8.0.4 hardware list names FortiAuthenticator 300F, 300G, 800F, 800G and 3000F. [Source, vendor docs](https://docs.fortinet.com/document/fortiauthenticator/8.0.4/release-notes/672076/hardware-and-vm-support) · [KB or guide](https://docs.fortinet.com/document/fortiauthenticator/6.6.11/release-notes/672076/hardware-and-vm-support)
- **FortiGate / FortiOS (FG-100E, FG-100EF, FG-101E)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.2.14, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FG-1500D, FG-1500DT)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.2.14, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FG-1200D, FG-3800D)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 7.0.19, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FG-5001D)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 6.4.16, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FG-30E, FWF-30E, FGR-35D, FG-50E, FWF-50E, FG-51E, FWF-51E, FG-52E)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 6.2.17, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)
- **FortiGate / FortiOS (FG-98D-POE, FG-240D, FG-280D)**: End of life; will not get IPsec / IKEv2. These models are not on the FortiOS 7.6 or 8.0 supported-model lists and top out at 6.0.18, so FortiOS PQC (7.6.1 or later) is not available; replace with a model on the 7.6/8.0 lists to get PQC. [Source, vendor announcement](https://community.fortinet.com/t5/FortiGate/Technical-Tip-Recommended-release-for-FortiOS/ta-p/227178) · [KB or guide](https://docs.fortinet.com/document/fortigate/7.6.7/fortios-release-notes/760203/introduction-and-supported-models)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### FortiManager

- **Crypto inventory**. Models: FortiManager and FortiNDR (cryptographic inventory). Announced. How to get it: not stated.
  What to do: Fortinet says FortiManager and FortiNDR can help inventory encryption in use, but no feature document was found; ask Fortinet for specifics.
  **Claim check:** The brief says FortiManager and FortiNDR can help build a cryptographic checklist, but no cryptographic-inventory feature is documented for either product.
  Notes: Fortinet solution brief states FortiManager and FortiNDR can help build a cryptographic checklist for data in motion. No product documentation for a PQC or CBOM inventory feature was found. The brief is dated 2026 with no day given.
  [Source, vendor docs](https://www.fortinet.com/content/dam/fortinet/assets/solution-guides/sb_quantum-threats.pdf)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **FortiGate / FortiOS (FortiOS FIPS 140-3 validation)**: CMVP certificate 5564 names FortiOS 7.2/7.4 only; PQC starts in FortiOS 7.6. No CMVP certificate for a FortiOS release with PQC was found. The FortiOS 7.6.5 Agentless VPN page says PQC groups are unavailable in FIPS-CC mode pending FIPS 140-3 approval. Claim check: Fortinet's brief lists FIPS 204/205 support, but the only FortiOS CMVP certificate found (5564) names FortiOS 7.2/7.4, which has no PQC, and the guide says PQC groups are unavailable in FIPS-CC mode. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5564)
- **FortiGate-VM / public cloud FortiGate (FortiGate-VM and cloud FortiGate)**: No VM- or cloud-specific PQC statement found. FortiOS PQC pages do not exclude or name VM platforms. See the FortiGate IPsec rows for the FortiOS feature. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide/482471/post-quantum-readiness)
- **FortiGate Secure SD-WAN (FortiGate SD-WAN overlays)**: No SD-WAN-specific PQC document found. SD-WAN overlays use FortiOS IPsec; the FortiGate IPsec rows describe that feature. Fortinet solution brief covers FortiGate NGFW PQC in FortiOS 7.6 and higher. [Source, vendor docs](https://www.fortinet.com/content/dam/fortinet/assets/solution-guides/sb-quantum-safe.pdf)
- **FortiGate / FortiOS (FortiGate firmware signing)**: No Fortinet document, advisory or datasheet found that names a PQC algorithm (ML-DSA, LMS, XMSS) for firmware image signing. Searched Fortinet docs search and web.
- **FortiGate / FortiOS (FortiGate secure boot)**: Only generic Fortinet secure-boot glossary material found; nothing on PQC boot-signature algorithms. Hardware root-of-trust chips and algorithms are not named in any PQC source.
- **FortiGate / FortiOS (FortiGate hardware root of trust (trusted platform / SoC))**: No Fortinet source found describing PQC in a hardware root of trust or trusted platform module on FortiGate NP or SoC parts.
- **FortiGuard (FortiGuard services connections)**: The FortiOS 8.0 proxy-mode page says the urlfilter TLS connection to FortiGuard does not yet support hybrid+ML-KEM. No other FortiGuard PQC statement found. Vendor states the urlfilter TLS connection to FortiGuard does not yet support hybrid+ML-KEM. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.fortinet.com/document/fortigate/8.0.0/new-features/771310/support-for-hybrid-pqc-ssl-deep-inspection-in-proxy-mode)
- **FortiAnalyzer (FortiAnalyzer (hardware and VM))**: FortiAnalyzer 8.0.3 release notes and docs search show no PQC item. FortiManager 8.0.x documents PQC, so FortiAnalyzer may differ; not stated. [Source, vendor docs](https://docs.fortinet.com/document/fortianalyzer/8.0.3/release-notes)
- **FortiClient / FortiClient EMS (FortiClient EMS)**: FortiClient EMS 8.0.1 release notes contain no PQC item for EMS server connections. EMS is only the place where the FortiClient VPN PQC profile is set. [Source, vendor docs](https://docs.fortinet.com/document/forticlient/8.0.1/ems-release-notes)
- **FortiSwitch (FortiSwitch (MACsec))**: No Fortinet source found describing PQC for MACsec key agreement on FortiSwitch or FortiGate.
- **FortiMail (FortiMail)**: FortiMail 8.0.2 release notes contain no PQC item; docs search found none. [Source, vendor docs](https://docs.fortinet.com/document/fortimail/8.0.2/release-notes)
- **FortiNAC (FortiNAC-F)**: Only the product page was read; docs search for post-quantum returned no FortiNAC document. [Source, vendor docs](https://docs.fortinet.com/product/fortinac)
- **FortiSIEM (FortiSIEM)**: FortiSIEM 7.6.0 release notes contain no PQC item. The only crypto-related FortiSIEM docs are FIPS 140-3 installation on RHEL. [Source, vendor docs](https://docs.fortinet.com/document/fortisiem/7.6.0/release-notes)
- **FortiDDoS (FortiDDoS)**: Only the product page was read; docs search for post-quantum returned no FortiDDoS document. [Source, vendor docs](https://docs.fortinet.com/product/fortiddos-be)
