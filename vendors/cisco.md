# Cisco

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security, Networking. Scope: Cisco networking and security products, including Meraki and Splunk. Two Cisco lines are called Cisco 8000 Series: the 8000 Series Secure Routers (IOS XE), which the part-number files cover, and the IOS XR service-provider routers (8201, 8608 and similar), which they do not.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/cisco.csv](../data/vendors/cisco.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

Checking a specific model or part number? See [Cisco part numbers](cisco-part-numbers.md).

## Available now

### Cisco 8000 Series Secure Routers (IOS XE)

- **IPsec / IKEv2 · ML-KEM-768, ML-KEM-1024**. Models: Cisco 8000 Series Secure Routers (autonomous mode); G2. From IOS XE 26.1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: software update.
  What to do: Run Cisco IOS XE 26.1 or later in autonomous mode on a Cisco 8000 Series Secure Router, add the pqc keyword with an ML-KEM algorithm to the IKEv2 proposal, use the optional keyword until all peers are upgraded, and set IKEv2 fragmentation MTU to 1400.
  **Claim check:** Migration guide says ML-KEM 'is enabled across the portfolio for IPsec VPN key exchange', but the IKEv2 configuration guide says PQC can be configured only on Cisco 8000 Series Secure Routers in autonomous mode.
  Notes: Configurable only in autonomous mode. Hybrid with a classical group (NIST P-256 or X25519). Not supported on GETVPN or IKEv1 in 26.1. PQC takes effect after the first IPsec rekey and needs set pfs. Page has no FIPS statement. Cisco 8000 Series Secure Router FAQ says exact support depends on model, release, protocol and mode. Migration guide says the Secure Network Processor (SNP) provides dedicated hardware engines for PQC algorithms and that ML-KEM key generation and encapsulation do not introduce significant latency. FAQ prints IPsec performance of up to 1.5 Gbps on the 8100 Series to up to 225 Gbps on the 8600 Series and says 'Zero throughput and tunnel scale impact is expected'; no handshake or connections-per-second figures are published.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/security-vpn/security-vpn/m-pqc-ikev2.html) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint)
- **SSH · ML-KEM-768, ML-KEM-1024, mlkem768x25519-sha256**. Models: Cisco 8000 Series Secure Routers (autonomous mode); G2. From IOS XE 26.1.1. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE 26.1.1 or later on a Cisco 8000 Series Secure Router, select an mlkem key exchange algorithm with the ip ssh server algorithm kex command, and confirm it with show ip ssh.
  Vendor's wording: mlkem768x25519-sha256, mlkem768nistp256-sha256, mlkem1024nistp384-sha384
  Notes: Algorithm names are from a Cisco Live EMEA 2026 slide showing the ip ssh server algorithm kex command. The 26.1.x release notes list Post Quantum Crypto for IKEv2 and SSH Sessions for Cisco 8000 Series Secure Routers in 26.1.1 but do not name the SSH algorithms. Slide does not state the default.
  [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKENT-2915.pdf) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/routers/secure-routers/cisco-8000-series-secure-routers-release-26-1-x.html)
- **MACsec · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: C8211-G2, C8221-G2, C8221L-G2, C8225-G2, C8231-G2, C8231-E-G2, C8235-G2, C8235-E-G2, C8255-G2-UCSXE, C8355-G2, C8375-E-G2, C8455-G2, C8475-G2, C8550-G2, C8570-G2. From IOS XE 26.1. Default not stated. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE 26.1 or later in autonomous mode with TLS 1.3 and set access-session pqc-type to pqc or hybrid on both the MACsec supplicant and authenticator; do not use FIPS mode with this feature.
  Vendor's wording: mlkem512, mlkem768, mlkem1024; hybrid: p256\_mlkem512, p384\_mlkem768, p521\_mlkem1024, x25519\_mlkem512, x448\_mlkem768, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024
  Notes: MACsec with EAP-TLS. TLS 1.3 is mandatory; TLS 1.0 and 1.2 are not supported with PQC. The page says PQC for EAP-TLS is not supported in FIPS mode in 26.1.1. Setting pqc-type on an unsupported platform shows a warning that only non-pqc is supported. The page's supported-platforms list names the C8200, C8300, C8400 and C8500 Series Secure Routers, so the models listed here are the Cisco 8200, 8300, 8400 and 8500 Series Secure Routers; the 8100 and 8600 Series are not named.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/security-vpn/security-vpn/post-quantum-cryptography-eap-tls.html) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint)
- **IPsec / IKEv2 · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Cisco 8000 Series Secure Routers (lab used C8235-G2). From IOS XE 26.2. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2 or later on a Cisco 8000 Series Secure Router and use ML-DSA certificates for IKEv2 authentication as shown in the Cisco DevNet IPsec series.
  Notes: Cisco DevNet article (September 1, 2026) reports ML-DSA signatures for IKEv2 working in a lab on IOS XE 26.2, including ML-DSA certificates from an external CA. Authentication stays classical unless ML-DSA certificates are configured. No release-note entry for this feature was found.
  [Source, vendor announcement](https://blogs.cisco.com/cisco-devnet/post-quantum-key-exchange-on-cisco-routers-ipsec-series-part-9) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint)
- **Secure boot · LMS**. Models: Cisco 8000 Series Secure Routers; G2. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. Runs in hardware. How to get it: software update.
  What to do: Check the Cisco 8000 Series Secure Routers data sheet and PQC FAQ for your model and use IOS XE 26.2.1 or later for signed ROMMON verification.
  Vendor's wording: LMS (NIST SP 800-208)
  Notes: FAQ (updated November 9, 2026) states LMS-signed ROMMON in present tense but gives no release or default. The Quantum-Ready Migration Guide ties quantum-resistant boot signatures to IOS XE 26.2.1. FAQ says check data sheets and the feature matrix for model-level support. Migration guide says a Hardware Root of Trust verifies the microcode and bootloader on the Cisco 8000 Series.
  [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/networking/sdwan-routers/8000-secure-routers/8000-secure-router-pqc-faq.html) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint)
- **Firmware signing · ML-DSA**. Models: Cisco 8000 Series Secure Routers; G2. Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: Use IOS XE 26.2.1 or later on a Cisco 8000 Series Secure Router and check the PQC FAQ and data sheet for model-level support.
  **Claim check:** FAQ words ML-DSA-signed IOS XE in present tense with no release, while the migration guide says ML-DSA quantum-safe signatures arrive with IOS XE 26.2.1.
  Vendor's wording: ML-DSA (FIPS 204)
  Notes: FAQ states ML-DSA-signed IOS XE in present tense with no release or default. The Quantum-Ready Migration Guide says the ML-DSA boot-signature hardening arrives with IOS XE 26.2.1.
  [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/networking/sdwan-routers/8000-secure-routers/8000-secure-router-pqc-faq.html) · [Announcement](https://blogs.cisco.com/networking/safeguard-your-wan-from-quantum-threats-part-2-the-cnsa-2-0-blueprint)

### Catalyst SD-WAN

- **IPsec / IKEv2 · ML-KEM-768, ML-KEM-1024**. Models: Cisco 8000 Series Secure Routers in SD-WAN mode; G2. From 26.2.1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE Catalyst SD-WAN 26.2.1 or later with Cisco Catalyst SD-WAN Manager 26.2.1 on a Cisco 8000 Series Secure Router, select IKEv2 as the data-plane keying method, set Post quantum encryption to PQC in the Fabric Security parcel, and require PQC once all peers are upgraded.
  Notes: Cisco's SD-WAN IKEv2 and post-quantum encryption chapter lists the feature in Cisco IOS XE Catalyst SD-WAN Release 26.2.1 and Cisco Catalyst SD-WAN Manager Release 26.2.1. The IKEv2 proposal takes ML-KEM-768 (the default) or ML-KEM-1024, with an option to fall back to a classical algorithm or to require PQC, and the chapter's example pairs it with a classical group. The chapter says ML-KEM-based PQC is supported only on Cisco 8000 Series Secure Routers. Manual and dynamic post-quantum preshared keys are also offered and are not ML-KEM. A change to the post-quantum option takes effect at the next IKEv2 authentication. The chapter has no FIPS statement.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/routers/sdwan/26x-later/security/security-configuration-guide/sd-wan-ikev2-and-post-quantum-encryption.html)

### Catalyst 8000 Edge and ASR 1000 (IOS XE)

- **IPsec / IKEv2 · PPK**. Models: Cisco Catalyst 8000V Edge Software, Cisco Catalyst 8300 Series Edge Platforms, Cisco ASR 1000 Series Aggregation Services Routers. From IOS XE 17.11.1a. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Upgrade to Cisco IOS XE 17.11.1a or later and configure a manual post-quantum pre-shared key (PPK) in the IKEv2 keyring on both peers.
  **Claim check:** PPK guide title says 'Quantum-Safe Encryption', but RFC 8784 mixes a pre-shared symmetric key into IKEv2 and does not establish session keys with a post-quantum KEM.
  Vendor's wording: RFC 8784 post-quantum pre-shared keys (manual PPK)
  Notes: Pre-shared-key mixing, not a NIST PQC algorithm. Manual PPK needs the same key provisioned out of band on both peers. Cisco Live EMEA 2026 slide.
  [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKENT-2915.pdf) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/sec-vpn/b-security-vpn/m-sec-cfg-quantum-encryption-ppk.html)

### Catalyst 8000 Edge and ISR 1000 (IOS XE)

- **IPsec / IKEv2 · PPK**. Models: Cisco 1000 Series Integrated Services Routers, Cisco Catalyst 8500 Series Edge Platforms. From IOS XE 17.12.1a. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Upgrade to Cisco IOS XE 17.12.1a or later and configure a manual post-quantum pre-shared key (PPK) in the IKEv2 keyring on both peers.
  **Claim check:** PPK guide title says 'Quantum-Safe Encryption', but RFC 8784 mixes a pre-shared symmetric key into IKEv2 and does not establish session keys with a post-quantum KEM.
  Vendor's wording: RFC 8784 post-quantum pre-shared keys (manual PPK)
  Notes: Pre-shared-key mixing, not a NIST PQC algorithm. Cisco Live EMEA 2026 slide.
  [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKENT-2915.pdf) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/sec-vpn/b-security-vpn/m-sec-cfg-quantum-encryption-ppk.html)

### Catalyst IR and ESR industrial routers (IOS XE)

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM**. Models: Cisco Catalyst IR1101, IR1800, IR8340, IR8140 Heavy Duty Series Routers; Cisco ESR6300 Embedded Series Router. From IOS XE 26.2.1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Upgrade to Cisco IOS XE 26.2.1 or later, enable IKEv2 fragmentation with an MTU of 1400, and upgrade hub routers before spokes so PQC proposals negotiate.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (hybrid with classical DH)
  Notes: Page says the proposal enables pqc mlkem768 optional by default, so a peer without PQC falls back to classical. Key establishment only; no PQ peer authentication. Hub should be upgraded before spokes. Page has no FIPS statement. Page title says IR8140 and some headings say IR8100.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/IIOT/routers/IR8140/software/b_ir8100-config-guide/m-post-quantum-cryptography.html)

### Catalyst 9000 Smart Switches (IOS XE)

- **Firmware signing · ML-DSA-87**. Models: Cisco C9350 Series, C9550 Series, C9610 Series Smart Switches. From IOS XE 26.2.1. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2.1 or later on a C9350, C9550 or C9610 Series switch and check with show software authenticity running.
  Vendor's wording: ML-DSA-87 (dual-signed with legacy RSA)
  Notes: Trustworthy Systems Guide: IOS XE images carry both a legacy RSA signature and an ML-DSA-87 signature; supported platforms verify ML-DSA-87 and others verify RSA. Default state not stated. Guide sample output uses development build names.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/tws/trustworthy-systems-guide/post-quantum-cryptography.html) · [Announcement](https://blogs.cisco.com/networking/securing-campus-and-branch-networks-from-boot-to-transport-with-full-stack-pqc)
- **Secure boot · LMS**. Models: Cisco C9610 Series Smart Switches; C9610-SUP-3; C9610-SUP-3XL; C9610R. From IOS XE 26.1.1a. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: software update.
  What to do: Run Cisco IOS XE 26.1.1a or later on a C9610 Series switch and check show software authenticity running and show software authenticity keys.
  Notes: Trustworthy Systems Guide: LMS-signed bootloader (ROMMON) verified by a microloader in the secure boot FPGA. The IOS XE 26.1.x release notes for the C9610 list the LMS-signed bootloader.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/tws/trustworthy-systems-guide/post-quantum-cryptography.html) · [Announcement](https://blogs.cisco.com/networking/securing-campus-and-branch-networks-from-boot-to-transport-with-full-stack-pqc)
- **Secure boot · LMS**. Models: Cisco C9350 Series, C9550 Series Smart Switches; C9350-12Y; C9350-24HX; C9350-24P; C9350-24S; C9350-24T; C9350-24U; C9350-24Y; C9350-48HM; C9350-48HX; C9350-48HXG; C9350-48HXN; C9350-48P; C9350-48S; C9350-48T; C9350-48TX; C9350-48U; C9550-24L4CD; C9550-32C; C9550-48L4CD; C9550-64C-XL; C9550-96L4D. From IOS XE 26.2.1. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2.1 or later on a C9350 or C9550 Series switch and check show software authenticity running and show software authenticity keys.
  Notes: Trustworthy Systems Guide ties the LMS-signed bootloader on the C9350 and C9550 to IOS XE 26.2.1.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/tws/trustworthy-systems-guide/post-quantum-cryptography.html) · [Announcement](https://blogs.cisco.com/networking/securing-campus-and-branch-networks-from-boot-to-transport-with-full-stack-pqc)
- **MACsec · hybrid-ML-KEM**. Models: Cisco C9350 Series Smart Switches; C9350-12Y; C9350-24HX; C9350-24P; C9350-24S; C9350-24T; C9350-24U; C9350-24Y; C9350-48HM; C9350-48HX; C9350-48HXG; C9350-48HXN; C9350-48P; C9350-48S; C9350-48T; C9350-48TX; C9350-48U. From IOS XE 26.1.1. Default not stated. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE 26.1.1 or later on a C9350 Series switch, configure an EAP profile for TLS and set access-session pqc-type to pqc or hybrid on both ends, and do not enable FIPS mode for PQC.
  Vendor's wording: ML-KEM (in TLS 1.3 handshake); key-exchange types all, hybrid, non-pqc, pqc
  Notes: Feature history lists MACsec PQC under 26.1.1 for the C9350 Series platform and names no other. The first C9350 image on the 26.1 train is 26.1.1a. Cisco lists MACsec PQC in the IOS XE 26.2.x release notes for the C9300, C9400, C9500H and C9600 but not in the 26.1.x or 26.2.x release notes for the C9350, C9550 or C9610. PQC with certificate-based MACsec is for local authentication only. Page says PQC algorithms do not support FIPS mode; hybrid and non-PQC do. RSA-based SUDI certificates are not supported for EAP-TLS 1.3 with the ACT2 chip.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/macsec/macsec-encryption-configuration-guide/macsec-encryption.html) · [Announcement](https://blogs.cisco.com/networking/securing-campus-and-branch-networks-from-boot-to-transport-with-full-stack-pqc)

### Catalyst 9000 switches (IOS XE)

- **MACsec · ML-KEM**. Models: Cisco Catalyst 9500H High Performance fixed switches; C9500-24Y4C; C9500-32C; C9500-32QC; C9500-48Y4C. From 26.2.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2.1 or later on a C9500H model and follow Cisco's MACsec encryption configuration guide to set up MACsec PQC; the guide documents the C9350 steps, so confirm the C9500H steps with Cisco.
  Vendor's wording: ML-KEM in the TLS 1.3 handshake (MACsec PQC)
  Notes: The IOS XE 26.2.x release notes list MACsec PQC for the C9500H: MACsec provides quantum-resistant protection for key establishment using ML-KEM in the TLS 1.3 handshake. The release notes name no hybrid or PQC-only mode for this series; Cisco's MACsec guide describes the C9350 configuration only.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9500/software/release/26-2/release_notes/ol-26-2-x-9500.html) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/macsec/macsec-encryption-configuration-guide/macsec-encryption.html)
- **MACsec · ML-KEM**. Models: Cisco Catalyst 9600 Series (C9606R chassis, C9600-SUP-1 and C9600X-SUP-2 supervisors); C9606R; C9600-SUP-1; C9600X-SUP-2. From 26.2.1. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2.1 or later on a C9600 model and follow Cisco's MACsec encryption configuration guide to set up MACsec PQC; the guide documents the C9350 steps, so confirm the C9600 steps with Cisco.
  Vendor's wording: ML-KEM in the TLS 1.3 handshake (MACsec PQC)
  Notes: The IOS XE 26.2.x release notes list C9600X-SUP-2 in their supported hardware table and MACsec PQC for the C9600: MACsec provides quantum-resistant protection for key establishment using ML-KEM in the TLS 1.3 handshake. The release notes name no hybrid or PQC-only mode for this series; Cisco's MACsec guide describes the C9350 configuration only.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9600/software/release/26-2/release_notes/ol-26-2-x-9600.html) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/macsec/macsec-encryption-configuration-guide/macsec-encryption.html)

### Catalyst 9800 / CW9800 wireless (IOS XE)

- **Management plane · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: Cisco Catalyst 9800 and CW9800 Series Wireless Controllers (controller web server). From 26.2.1. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Cisco IOS XE 26.2.1 or later on the controller and use TLS 1.3 clients; set ip http secure-pqc-type to control which group types the web server offers. This protects controller web management sessions only.
  Vendor's wording: ML-KEM groups in TLS 1.3 for the controller web server: mlkem512, mlkem768, mlkem1024; hybrid p256\_mlkem512, p384\_mlkem768, p521\_mlkem1024, x25519\_mlkem512, x448\_mlkem768, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024
  Notes: The IOS XE 26.2.x release notes for the Catalyst 9800 list Post-Quantum Cryptography Support for the Web Server. Cisco's web admin settings guide says the controller web server offers all PQC-only, hybrid and classical groups by default, and that PQC groups need TLS 1.3 on the client. In FIPS mode the PQC-only groups are off and the hybrid groups p256\_mlkem512 and p384\_mlkem768 remain. The guide says handshakes can take longer and throughput may fall on hardware with limited resources. It applies to the web UI, not to web authentication. The release notes name no controller model.
  [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-1/configuration-guide/wl-26-1-cg/web-admin-settings/info-about-web-admin-settings.html)

### Nexus (NX-OS)

- **MACsec · PPK**. Models: N9K-C93xx family (NX-OS specific hardware). From NX-OS 10.4(3)F. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Run NX-OS 10.4(3)F or later on an N9K-C93xx switch and use MACsec with a Cisco SKIP supplied post-quantum pre-shared key.
  Vendor's wording: RFC 8784 post-quantum pre-shared keys (Cisco SKIP)
  Notes: Slide from a Cisco Live EMEA 2026 deck lists PPK with Cisco SKIP on NX-OS 10.4(3)F for the N9K-C93xx family. Pre-shared-key mixing, not a NIST PQC algorithm.
  [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)

### Cisco IOS XR (service provider)

- **MACsec · PPK**. Models: NCS540, NCS5500, NCS5700, Cisco 8000 (IOS XR 7.9.1); ASR9000 (IOS XR 7.10.1). From IOS XR 7.9.1 (NCS540, NCS5500, NCS5700, 8000); 7.10.1 (ASR9000). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Run IOS XR 7.9.1 or later on NCS540, NCS5500, NCS5700 or Cisco 8000, or IOS XR 7.10.1 or later on ASR9000, and use MACsec with Cisco SKS or SKIP supplied pre-shared keys.
  Vendor's wording: RFC 8784 post-quantum pre-shared keys (Cisco SKS and SKIP)
  Notes: Slide from a Cisco Live EMEA 2026 deck. Pre-shared-key mixing, not a NIST PQC algorithm.
  [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)

### Secure Firewall ASA

- **IPsec / IKEv2**. Models: Cisco Secure Firewall ASA. From ASA 9.19. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Upgrade to ASA 9.19 or later for the IKEv2 hybrid key exchange framework; ML-KEM itself is not stated as available.
  **Claim check:** Cisco's blog says ASA 9.19 supports hybrid key exchange (RFC 9242, RFC 9370) and that ML-KEM is planned for ASA 9.25.
  Vendor's wording: RFC 9242, RFC 9370 (hybrid key exchange in IKEv2)
  Notes: Cisco blog says ASA 9.19 supports RFC 9242 and RFC 9370, the hybrid key exchange framework. A PQC algorithm such as ML-KEM is planned for ASA 9.25.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)
- **IPsec / IKEv2 · PPK**. Models: Cisco Secure Firewall ASA. From ASA 9.18. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Upgrade to ASA 9.18 or later and configure a post-quantum pre-shared key per RFC 8784 in the IKEv2 policy.
  Vendor's wording: RFC 8784 post-quantum pre-shared keys
  Notes: Cisco blog says ASA 9.18 supports RFC 8784. A Cisco Live EMEA 2026 slide says PPK is for ASA only, not FTD, and lists a different ASA version. Pre-shared-key mixing, not a NIST PQC algorithm.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)

### Splunk Enterprise

- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: Splunk Enterprise. From 10.4. Opt-in: has to be turned on. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to Splunk Enterprise 10.4 or later, list PQC groups in the \[tls1.3\] stanza of server.conf, keep a classical group for Chrome, and do not use it in FIPS mode.
  Vendor's wording: X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, MLKEM512, MLKEM768, MLKEM1024
  Notes: Splunk Enterprise 10.4 adds PQC for TLS 1.3 on HEC, Splunk-to-Splunk forwarding, Splunk Web and the management port; Golang sidecars support only X25519MLKEM768; KV Store and CLI are not supported. Groups are set in a \[tls1.3\] stanza in server.conf. Page says not to use PQC where FIPS compliance is required. Chrome does not support PQC groups, so keep a classical group such as X25519.
  [Source, vendor docs](https://help.splunk.com/en/splunk-enterprise/administer/manage-users-and-security/10.4/secure-splunk-platform-communications-with-transport-layer-security-certificates/post-quantum-cryptography-support-in-splunk-enterprise-10.4)

### Cisco cryptographic modules (CMVP)

- **Other · ML-KEM**. Models: Cisco Go Cryptographic Module based on the Geomys Go Cryptographic Module, FIPS 140-3 certificate #5324. Default not stated. Works in FIPS mode. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: not stated.
  What to do: Certificate #5324 validates ML-KEM in the Cisco Go Cryptographic Module; ask Cisco which of your products embed this module before assuming FIPS-validated ML-KEM.
  Vendor's wording: ML-KEM EncapDecap, ML-KEM KeyGen
  Notes: Active FIPS 140-3 level 1 software module, initial validation June 10, 2026, sunset April 26, 2031. Approved list includes ML-KEM but not ML-DSA or SLH-DSA. NIST page does not say which Cisco products embed this module.
  [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5324)

## Planned or in preview

### Cisco IOS XE routing (enterprise)

- **TLS**. Models: Secure Router 8131H, 8151H-C, 8211, 8221, 8221L, 8225, 8650; Cisco 8255 Secure Router Node (Unified Edge). Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No release is named; ask Cisco which IOS XE release adds TLS, DTLS and PQC authentication for these routers and plan for June 2027 at the earliest.
  Notes: Roadmap Timeline 2 (by June 2027) lists TLS, DTLS and authentication capabilities for enterprise routing on IOS XE. The product names are the router launches named on the Cisco Live US 2026 announcements page of the roadmap. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Catalyst SD-WAN

- **TLS · ML-KEM**. Models: Cisco 8000 Series Secure Routers in SD-WAN mode. Announced (November 9, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: not stated.
  What to do: No SD-WAN release is named; ask Cisco which Catalyst SD-WAN release enables ML-KEM on the control plane before planning an upgrade.
  **Claim check:** FAQ words SD-WAN control plane and data plane PQC in present tense with no release, while a Cisco Live slide marks SD-WAN as not post-quantum and the migration guide says native IKEv2 data plane tunnels come in future releases.
  Vendor's wording: ML-KEM (TLS 1.3 based)
  Notes: FAQ (updated November 9, 2026) says the control plane uses a TLS 1.3-based ML-KEM implementation but gives no release. A Cisco Live EMEA 2026 slide (BRKSEC-2175) lists SD-WAN PQC as planned for the second half of 2026 on Cisco 8000 Secure Routers.
  [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/networking/sdwan-routers/8000-secure-routers/8000-secure-router-pqc-faq.html)

### Catalyst 9000 Smart Switches (IOS XE)

- **IPsec / IKEv2**. Models: Cisco C9550 Fixed Core Switches, C9350 Fixed Access Switches. Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Use C9550 or C9350 hardware; Cisco's roadmap targets IPsec, SSH and TLS PQC by December 2026 with no release number, so check the release notes of your IOS XE 26.x release.
  **Claim check:** Cisco's May 26, 2026 blog (https://blogs.cisco.com/networking/securing-campus-and-branch-networks-from-boot-to-transport-with-full-stack-pqc) says IOS XE "introduces" ML-KEM for SSH, MACsec, IPsec and TLS on C9000 Smart Switches. Cisco's roadmap lists "IPsec, MACsec, SSH, TLS" for enterprise switching (IOS-XE) by December 2026 and names C9550 and C9350 in its announcements table; neither gives a per-feature release for switches.
  Vendor's wording: Not named in the roadmap
  Notes: Roadmap lists IPsec, MACsec, SSH and TLS for enterprise switching by December 2026 and names C9550 and C9350 on the Cisco Live US 2026 announcements page. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Catalyst 9800 / CW9800 wireless (IOS XE)

- **IPsec / IKEv2**. Models: Cisco CW9800H1, CW9800H1-MCG, CW9800H2, CW9800M, CW9800L, CW9800L-MCG (future shipments). Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No release is named; PQC on wireless controllers is tied to the CW9800 models listed and a December 2026 target, so ask Cisco whether units already installed can take it. The roadmap does not say.
  Notes: Roadmap lists IPsec, MACsec, SSH and TLS for IOS XE wireless by December 2026 and names these CW9800 models as future shipments. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Cisco wireless (IOS XE)

- **Other**. Models: Cisco wireless controllers and access points. Announced (target 2027-01 (OTA); 2027-06 (DTLS)). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No release is named; Cisco targets over-the-air PQC security profiles 16 and 18 for early January 2027, so plan around that date.
  Notes: Roadmap: over-the-air PQC support with security profiles 16 and 18 coming early January 2027, and DTLS for RADSec, TACACS, LDAP, CAPWAP and VxLAN plus more TLS 1.3 applications by June 2027. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Nexus (NX-OS)

- **SSH**. Models: Cisco Nexus 9000 Series, including N9300 Fixed Switch (P200 based). Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No NX-OS release is named; check the Nexus 9000 release notes for PQC SSH before relying on it, and note the N9300 Fixed Switch (P200 based) is the platform Cisco names.
  Notes: Roadmap lists SSH for NX-OS by December 2026 and the N9300 Fixed Switch (P200 based) as a planned quantum-safe product. Algorithms are not named. The NX-OS 10.6 release notes have no PQC entry. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **MACsec**. Models: Cisco Nexus 9000 Series (NX-OS). Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No NX-OS release is named; Cisco targets PQC MACsec on Nexus by June 2027, so use PPK where needed today.
  Notes: Roadmap Timeline 2 (by June 2027) lists MACsec for NX-OS. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Nexus Dashboard

- **SSH**. Models: Cisco Nexus Dashboard. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No release is named; Cisco targets PQC SSH on Nexus Dashboard by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027) lists SSH for Nexus Dashboard. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Cisco ACI

- **TLS**. Models: Cisco ACI. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No release is named; Cisco targets PQC TLS for the ACI HTTPS and API and SSH rescue-user access by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027) lists SSH for rescue user access and TLS for HTTPS and API. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Cisco IOS XR (service provider)

- **MACsec**. Models: Cisco 8000 (IOS XR), NCS5700 (excluding NCS57C3), NCS540 series (excluding N540-ACC-SYS, N540X-ACC-SYS, N540-24Z8Q2C-SYS). Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No IOS XR release is named; check IOS XR release notes for the platforms listed and note the excluded NCS57C3, N540-ACC-SYS, N540X-ACC-SYS and N540-24Z8Q2C-SYS models.
  Notes: Roadmap lists MACsec, SSH and TLS for IOS XR by December 2026, software release only, and EAP-TLS for MACsec on all MACsec-capable IOS XR platforms. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Secure Firewall Threat Defense (FTD)

- **IPsec / IKEv2 · ML-KEM**. Models: Cisco Secure Firewall Threat Defense. From 10.5. Announced (target late 2026 (blog April 13, 2026)). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Plan to upgrade to Secure Firewall Threat Defense 10.5 once it is released; no release notes confirm availability yet.
  **Claim check:** Blog targets FTD 10.5 ML-KEM for late 2026, while Cisco's roadmap PDF lists firewall IPsec, SSH and TLS decryption under the June 2027 target.
  Vendor's wording: ML-KEM (FIPS 203)
  Notes: Cisco blog says FTD 10.5 and ASA 9.25 are targeted for general availability in late 2026 with ML-KEM, SKIP and TLS decryption with PQC. No FTD 10.5 release notes entry was found. Blog states features and timelines may change and makes no FIPS claim. The roadmap PDF lists firewall IPsec by June 2027.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)
- **TLS · ML-KEM**. Models: Cisco Secure Firewall Threat Defense and ASA. From 10.5. Announced (target late 2026 (blog April 13, 2026)). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Plan for FTD 10.5 for TLS decryption with PQC; no release notes confirm availability yet.
  Vendor's wording: ML-KEM (FIPS 203) in TLS decryption
  Notes: Blog lists TLS decryption with PQC for FTD 10.5. QUIC decryption with PQC and PQC metadata logging are planned for 11.0.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)
- **Firmware signing · ML-DSA, SLH-DSA**. Models: Cisco Secure Firewall Threat Defense and ASA. From 11.0. Announced (target 2H 2027 (blog April 13, 2026)). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: No release exists yet; Cisco's public plan is FTD and ASA 11.0 in the second half of 2027.
  Vendor's wording: ML-DSA (FIPS 204), SLH-DSA (FIPS 205)
  Notes: Blog plans ML-DSA and SLH-DSA with FTD and ASA 11.0 in the second half of calendar year 2027. The blog does not say which functions use them beyond signatures.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)

### Secure Firewall ASA

- **IPsec / IKEv2 · ML-KEM**. Models: Cisco Secure Firewall ASA. From ASA 9.25. Announced (target late 2026 (blog April 13, 2026)). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: software update.
  What to do: Plan to upgrade to ASA 9.25 once it is released and confirm the version against Cisco ASA release notes.
  Vendor's wording: ML-KEM (FIPS 203)
  Notes: Cisco blog targets ASA 9.25 for general availability in late 2026. Other Cisco material lists a different ASA version, so confirm in release notes. Blog makes no FIPS claim.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)

### Secure Firewall remote access VPN

- **VPN client · ML-KEM, ML-DSA**. Models: Cisco Secure Firewall ASA and FTD remote access VPN over TLS or DTLS. From 11.0. Announced (target 2H 2027 (blog April 13, 2026)). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. How to get it: software update.
  What to do: No release exists yet; Cisco's public plan is ASA and FTD 11.0, pending draft RFCs, so use classical remote access VPN until then.
  Notes: Blog says remote access VPN over TLS or DTLS with ML-KEM and ML-DSA is planned for ASA and FTD 11.0, pending draft RFCs; DTLS depends on DTLS 1.3 in OpenSSL with no confirmed timeline. Secure Client is not named in the blog.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)

### Secure Firewall

- **Secure boot**. Models: Secure Firewall 1200 and 6100 Series; future PQC SKUs for 1200, 3100, 4200 and 6100. Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: Secure Firewall 1200 and 6100 Series are expected to get PQC secure boot by software update; most firewalls released before 2025 are expected to lack the hardware, so ask Cisco about your model.
  Notes: Blog says the 1200 and 6100 Series have the hardware for PQC secure boot and should get it by software update, future platforms will ship with it, and most platforms released before 2025 lack the hardware. Roadmap lists future PQC SKUs for 1200, 3100, 4200 and 6100. Algorithms are not named.
  [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)
- **SSH**. Models: Cisco Secure Firewall (ASA, FTD). Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: No release is named; Cisco's roadmap targets firewall PQC SSH by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027) lists IPsec, SSH and TLS decryption for the firewall row. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Cisco Secure Client (AnyConnect)

- **VPN client**. Models: Cisco Secure Client. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No Secure Client release is named; Cisco targets PQC IPsec for Secure Client by June 2027, so keep the client current and check its release notes.
  Notes: Roadmap Timeline 2 (by June 2027) lists IPsec for Secure Client. Algorithms are not named. No Secure Client release note mentions PQC. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Identity Services Engine (ISE)

- **Management plane**. Models: Cisco Identity Services Engine. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No ISE release is named; Cisco targets PQC for ISE protocols by June 2027, so check the ISE compatibility guide for your version.
  Notes: Roadmap Timeline 2 (by June 2027) lists RADIUS, EAP, TACACS, HTTPS (critical services), LDAPS, IPsec and SSH. A Cisco Live EMEA 2026 slide marked ISE RADIUS and TACACS+ as not post-quantum. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Meraki Dashboard

- **TLS**. Models: Cisco Meraki Dashboard. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: not stated.
  What to do: No customer action is documented; Cisco targets hybrid PQC TLS for Meraki management communications by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027): TLS implemented in Secure OS, NGINX and Envoy Gateway, with a hybrid configuration for secure management communications. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Duo

- **TLS**. Models: Cisco Duo (Commercial and Federal). Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No customer action is documented; Cisco targets PQC TLS for Duo by June 2027 with fallback for systems not yet updated.
  Notes: Roadmap Timeline 2 (by June 2027): TLS with fallback options for systems not yet updated in customer environments. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Webex

- **TLS**. Models: Webex App and Webex Devices. Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No customer action is documented; keep Webex App and devices current for the December 2026 target.
  Notes: Roadmap lists TLS and MLS for Webex App and Devices supporting end-to-end encrypted meetings by December 2026. Algorithms are not named. A Cisco Live EMEA 2026 slide marked Webex as not post-quantum. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### ThousandEyes

- **TLS**. Models: Cisco ThousandEyes agents and APIs. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No customer action is documented; Cisco targets PQC TLS for ThousandEyes agents and APIs by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027): TLS for agent communications and APIs. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Firmware signing**. Models: Cisco ThousandEyes embedded agents. Announced (target 2027-06). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: No customer action is documented; Cisco targets PQC-enabled signing for embedded agents by June 2027.
  Notes: Roadmap Timeline 2 (by June 2027) lists PQC-enabled signing for the embedded agents. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Splunk Cloud

- **TLS**. Models: All DoD IL5 authorized Splunk Cloud offerings. Announced (target 2026-12). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: not stated.
  What to do: No customer action is documented; Cisco targets hybrid PQC for DoD IL5 authorized Splunk cloud offerings by December 2026.
  **Claim check:** Cisco's roadmap lists hybrid PQC for DoD IL5 Splunk Cloud. Splunk's Enterprise 10.4 page says PQC is not supported in FIPS mode.
  Notes: Roadmap lists hybrid PQC capabilities for all DoD IL5 authorized Splunk cloud offerings by December 2026. Algorithms are not named. Roadmap page states it may change without notice and was last updated November 4, 2026.
  [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)

### Cisco UCS

- **Management plane**. Models: Cisco UCS Manager and CIMC (UCS C-, B- and X-Series). Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No UCS Manager or CIMC release has PQC yet; Cisco says CiscoSSL and CiscoSSH are in early testing, so ask Cisco for a release.
  Vendor's wording: The guide's CNSA 2.0 algorithm table; no UCS release is named
  Notes: Hardening guide says CiscoSSL and CiscoSSH, the crypto modules in UCSM and CIMC, are in early testing before general availability. Guide says in-field hardware upgrades for PQC are not warranted in most cases. No models, firmware versions or dates are stated.
  [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html)

## Can't be upgraded

- **Catalyst 8000 Edge (IOS XE) (C8200-1N-4T, C8200L-1N-4T, C8300-1N1S-4T2X, C8300-1N1S-6T, C8300-2N2S-4T2X, C8300-2N2S-6T, C8500-12X, C8500-12X4QC, C8500-20X6C, C8500L-8S4X; Catalyst 8000 first generation)**: Not supported, per the vendor's own statement. Newer hardware is needed. Replace first-generation Catalyst 8200, 8300 and 8500 routers with a Cisco 8000 Series Secure Router to get ML-KEM IKEv2; until then use RFC 8784 post-quantum preshared keys (IOS XE 17.11 and later, 17.12.1a for the C8500), which do not use ML-KEM. [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf) · [Announcement](https://www.cisco.com/c/en/us/products/collateral/networking/sdwan-routers/8000-secure-routers/8000-secure-router-pqc-faq.pdf) · [KB or guide](https://www.cisco.com/c/en/us/td/docs/routers/sdwan/26x-later/security/security-configuration-guide/sd-wan-ikev2-and-post-quantum-encryption.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (C1112-8P, C1113-8P, C1113-8PM, C1116-4P, C1117-4P, C1117-4PM, C1131-8PLTEPWA, C1131-8PLTEPWB, C1131-8PLTEPWD, C1131-8PLTEPWE, C1131-8PLTEPWF, C1131-8PLTEPWQ, C1131-8PLTEPWZ, C1131-8PWA, C1131-8PWB, C1131-8PWD, C1131-8PWE, C1131-8PWQ, C1131-8PWS, C1131-8PWZ, C1131X-8PLTEPWA, C1131X-8PLTEPWB, C1131X-8PLTEPWD, C1131X-8PLTEPWE, C1131X-8PLTEPWK, C1131X-8PLTEPWQ, C1131X-8PLTEPWZ, C1131X-8PWA, C1131X-8PWB, C1131X-8PWD, C1131X-8PWE, C1131X-8PWK, C1131X-8PWQ, C1131X-8PWS, C1131X-8PWZ, C1161-8P, C1161-8PLTEP, C1161X-8P and C1161X-8PLTEP)**: Not supported, per the vendor's end-of-life or end-of-sale notice. Newer hardware is needed. Replace it with a Cisco 8000 Series Secure Router to get ML-KEM for IKEv2: its last supported release is IOS XE 26.2, and Cisco's guide puts ML-KEM IKEv2 only on the Secure Routers. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/c1112-1113-1116-1117-1131-1161-series-isr-eol.html)
- **Cisco ISR 900 (IOS) (Cisco 900 Series Integrated Services Routers)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is Cisco IOS 15.9.3, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/900-series-integrated-services-routers-isr/isr-900-series-routers-licenses-accessories-eol.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (ISR1100-4G, ISR1100-4GLTEGB, ISR1100-4GLTENA, ISR1100-6G, ISR1100X-4G and ISR1100X-6G)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.18, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/isr1100-isr1100x-series-routers-eol.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (C1111-4PLTEEA, C1111-4PLTEEA-DNA, C1111-4PLTELA, C1111-4PLTELA-DNA, C1111-8PLTEEA, C1111-8PLTEEA-DNA, C1111-8PLTELA, C1111-8PLTELA-DNA, C1112-8PLTEEA, C1113-8PLTEEA, C1113-8PLTELA, C1113-8PMLTEEA, C1116-4PLTEEA, C1116-4PLTEEAPM, C1117-4PLTEEA, C1117-4PLTEEAPM, C1117-4PLTELA and C1117-4PMLTEEA)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.15, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/select-isr-1000-routers-integrated-cat-6-lte-eol.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (C1118-8P and C1128-8PLTEP)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.15, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/select-isr-1000-routers-g-shdsl-wan-interface-eol.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (C1101-4P, C1101-4PLTEP, C1109-2PLTEGB, C1109-2PLTEUS and C1109-2PLTEVZ)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.18, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/select-isr-1101-1109-series-routers-eol.html)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (C1111-4P, C1111-4P-DNA, C1111-8P, C1111-8P-DNA and C1111X-8P)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.18, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/1000-series-integrated-services-routers-isr/isr-1111-series-ethernet-routers-eol.html)
- **Cisco ISR 4000 (IOS XE) (ISR4221, ISR4321, ISR4331, ISR4351, ISR4431 and ISR4451-X (Cisco ISR4200, ISR4300 and select ISR4400))**: End of life; will not get IPsec / IKEv2. Replace it: its last supported IOS XE trains are 17.9.x and 17.12.x, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/4000-series-integrated-services-routers-isr/select-isr4k-series-platform-eol.html)
- **Cisco ISR 4000 (IOS XE) (ISR4461)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported IOS XE train is 17.18.x, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/4000-series-integrated-services-routers-isr/isr4461-series-platform-eol.html)
- **Catalyst 9000 switches (IOS XE) (C9400-SUP-1, C9400-SUP-1XL and C9400-SUP-1XL-Y)**: End of life; will not get MACsec. Replace the supervisor; Cisco's notice names the C9400X-SUP-2 for the C9400-SUP-1 and the C9400X-SUP-2XL for the C9400-SUP-1XL and C9400-SUP-1XL-Y. The 9400 IOS XE 26.2.x release notes list MACsec PQC without naming supervisors, so confirm it with Cisco for the new one. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9400-series-switches/catalyst-9400-series-supervisor-module-eol.html)
- **Catalyst 8000 Edge (IOS XE) (C8200-UCPE-1N8)**: End of life; will not get IPsec / IKEv2. Replace it: its last supported release is IOS XE 17.18, and Cisco's ML-KEM IKEv2 is on Cisco 8000 Series Secure Routers from IOS XE 26.1. [Source, vendor announcement](https://www.cisco.com/c/en/us/products/collateral/routers/catalyst-8200-series-edge-ucpe/catalyst-8200-series-edge-ucpe-eol.html)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Cisco IQ

- **Crypto inventory**. Models: Cisco IQ (Quantum Safe Infrastructure assessments). How to get it: not stated.
  What to do: Use the Cisco IQ Quantum Safe Infrastructure assessment to review quantum readiness of IOS XE, IOS-XR, NX-OS, ACI, Secure Firewall Threat Defense and ASA devices; ASR 1000 and ISR 4000 are not covered.
  Notes: Cisco IQ what's-new page lists Quantum Safe Infrastructure under July 24, 2026 (page header says updated July 23, 2026). The Assessments module evaluates the network against emerging post-quantum standards and ranks findings by risk. Coverage is Cisco IOS XE (excluding ASR 1000 and ISR 4000), IOS-XR, NX-OS, ACI, and Secure Firewall Threat Defense and ASA.
  [Source, vendor docs](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html)
- **Crypto inventory**. Models: Cisco IQ (device cryptographic bill of materials, CBOM). Preview (July 24, 2026). How to get it: not stated.
  What to do: Cisco IQ lists the device CBOM feature as beta; check the Cisco IQ what's-new page for general availability.
  Notes: Cisco IQ what's-new page says the device cryptographic bill of materials (CBOM) feature is in beta.
  [Source, vendor docs](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Catalyst 8000 Edge (IOS XE) (Cisco Catalyst 8000 Family (roadmap slide; its later slide excludes first-generation Catalyst 8200, 8300 and 8500))**: Cisco Live EMEA 2026 session BRKSEC-2175 has a roadmap table line for native PQC (FIPS 203) and RFC 9370/9242 in IOS XE in calendar 2026 on 'Catalyst 8000 Family (Others planned)'. A later slide in the same deck, titled 'No Post Quantum in Gen 1 Routers', lists Catalyst 8200, 8300 and 8500 Gen 1 Series Routers without post-quantum IKEv2, SSH or TLS 1.3, and 'Post Quantum in Gen 2 Routers' lists Cisco 8000 Series Gen 2 Secure Routers. Cisco's IOS XE 26.1 IKEv2 guide says PQC can be configured only on Cisco 8000 Series Secure Routers. [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)
- **Catalyst 9000 switches (IOS XE) (Cisco Catalyst 9200, 9300, 9400, 9500 and 9600 Series switches other than those in the MACsec PQC rows)**: Cisco's roadmap and Trustworthy Systems Guide name only C9350, C9550 and C9610. The IOS XE 26.2.x release notes for the Catalyst 9300 and 9400 list MACsec PQC without naming models, while Cisco's MACsec guide names the C9350 only; Cisco's PQC page says support for one model does not establish support across a product family. [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Catalyst 9800 wireless controllers (IOS XE) (Cisco Catalyst 9800 Series Wireless Controllers (earlier models))**: Roadmap names only the CW9800 models as future shipments; earlier C9800 controllers are not named. No Cisco document on Catalyst 9800 PQC was found. [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Cisco MDS 9000 (Cisco MDS 9124V, 9148V, 9396V and MDS 9000 directors (TrustSec FC link encryption))**: Cisco blog (May 1, 2025) calls AES-256 TrustSec Fibre Channel link encryption quantum resistant citing ETSI GR QSC 006; it names no NIST PQC algorithm such as ML-KEM and no FIPS status. No MDS PQC release was found. Key exchange: not post-quantum ready. Claim check: Cisco's blog says AES-256 'elevates the solution to become quantum resistant'. It names no post-quantum KEM. [Source, vendor announcement](https://blogs.cisco.com/datacenter/bringing-quantum-resistance-to-cisco-mds-9000-with-trustsec-fc-link-encryption)
- **Secure Firewall Management Center (Cisco Secure Firewall Management Center (FMC), Firewall Device Manager (FDM))**: The firewall roadmap blog does not mention FMC or FDM. Management web server PQC depends on web server library readiness, per the blog. [Source, vendor announcement](https://blogs.cisco.com/security/preparing-for-post-quantum-cryptography-the-secure-firewall-roadmap)
- **Meraki MX, MS, MR (Cisco Meraki MX, MS, MR)**: No PQC statement for Meraki MX, MS or MR devices appears on the Cisco roadmap, and no Cisco PQC page covering them was found. [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Catalyst Center (Cisco Catalyst Center)**: Catalyst Center is not listed on the November 4, 2026 roadmap. [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Umbrella and Secure Access (Cisco Umbrella, Cisco Secure Access)**: A Cisco Live EMEA 2026 slide (BRKSEC-2175) marks Umbrella and Secure Access as not post-quantum. Neither is on the November 4, 2026 roadmap. Slide is a conference deck and may predate changes. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)
- **Unified Communications Manager (Cisco Unified Communications Manager (CUCM))**: A Cisco Live EMEA 2026 slide (BRKSEC-2175) marks CUCM as not post-quantum. Slide is a conference deck and may predate changes. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)
- **Web and network security appliances (Cisco Secure Web Appliance (WSA), Secure Network Analytics, XDR, Secure Malware Analytics (SMA))**: A Cisco Live EMEA 2026 slide (BRKSEC-2175) marks WSA and SNA/XDR/SMA as not post-quantum. Slide is a conference deck and may predate changes. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2026/pdf/BRKSEC-2175.pdf)
- **Cisco UCS (Cisco UCS C-, B- and X-Series servers)**: Guide says many Cisco devices support LDWM (a precursor of LMS) for bootloader validation and lists PQC image signing and device identity as new-hardware priorities, with no UCS model or version named. [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html)
- **Cisco Intersight (Cisco Intersight)**: Intersight hardening guide has the same Post Quantum Cryptography and UCS section as the UCS Manager guide and names no Intersight service release. [Source, vendor docs](https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html)
- **Cisco cryptographic modules (CMVP) (CiscoSSL FIPS Provider, FIPS 140-3 certificate #5417)**: Active FIPS 140-3 certificate, initial validation July 15, 2026, sunset July 14, 2031. The approved algorithm list on the NIST page has no ML-KEM, ML-DSA, SLH-DSA or LMS. Key exchange: not post-quantum ready. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5417)
- **Cisco cryptographic modules (CMVP) (CiscoSSL FIPS Provider, FIPS 140-3 certificate #5430)**: Active FIPS 140-3 certificate, initial validation July 21, 2026, update September 9, 2026, sunset November 17, 2029. The approved algorithm list on the NIST page has no ML-KEM, ML-DSA, SLH-DSA or LMS. Key exchange: not post-quantum ready. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5430)
- **Cisco ISR 4000 (IOS XE) (Cisco ISR 4000 Series (ISR4K))**: Cisco's migration guide says: "Identify legacy ISR4K and ASR1K assets that lack the Secure Network Processor (SNP) required for line-rate ML-KEM." It also says to begin the procurement and staging of Cisco 8000 Series Secure Routers. The ML-KEM IKEv2 guide covers only Cisco 8000 Series Secure Routers, and the RFC 8784 PPK guide does not list ISR 4000. Cisco IQ Quantum Safe Infrastructure coverage does not include ISR 4000 or ASR 1000. End-of-sale notice for ISR4221, ISR4321, ISR4331, ISR4351, ISR4431 and ISR4451: last order date November 7, 2023, last date of support November 30, 2028. Cisco does not say that ISR 4000 cannot get ML-KEM, and has announced no ML-KEM release for it. [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/Quantum-Ready-Migration-Guide.html) · [KB or guide](https://www.cisco.com/c/en/us/products/collateral/routers/4000-series-integrated-services-routers-isr/select-isr4k-series-platform-eol.html)
- **Cisco ASR 1000 (IOS XE) (Cisco ASR 1000 Series (ASR1K); end-of-sale notice covers ASR1001-X and ASR1002-X)**: Cisco's migration guide says: "Identify legacy ISR4K and ASR1K assets that lack the Secure Network Processor (SNP) required for line-rate ML-KEM." It also says to begin the procurement and staging of Cisco 8000 Series Secure Routers. ASR 1000 is listed for RFC 8784 PPK from IOS XE 17.11.1a. End-of-sale notice for ASR1001-X, ASR1002-X, ASR1000-6TGE and ASR1000-2T+20X1GE: end-of-sale August 1, 2022, last date of support July 31, 2027. Other ASR 1000 models have their own notices. Cisco does not say that ASR 1000 cannot get ML-KEM, and has announced no ML-KEM release for it. [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/Quantum-Ready-Migration-Guide.html) · [KB or guide](https://www.cisco.com/c/en/us/products/collateral/routers/asr-1000-series-aggregation-services-routers/asr1001-x-1002-x-eol.html)
- **Cisco IOS XR (service provider) (NCS57C3, N540-ACC-SYS, N540X-ACC-SYS, N540-24Z8Q2C-SYS)**: Inferred from absence: NCS57C3 and three NCS540 models are excluded from the platform list for the IOS XR quantum-safe release; the vendor does not say it is unsupported. Roadmap lists the IOS XR quantum-safe software release for Cisco 8000, NCS5700 (excluding NCS57C3) and NCS540 series (excluding N540-ACC-SYS, N540X-ACC-SYS, N540-24Z8Q2C-SYS). The exclusion is printed in the platform list; Cisco gives no reason and no replacement. Roadmap page states it may change without notice and was last updated November 4, 2026. [Source, vendor docs](https://www.cisco.com/c/dam/en_us/about/doing_business/trust-center/docs/quantum-safe-communications-roadmap.pdf)
- **Catalyst 8000 Edge and ISR 1000 (IOS XE) (Cisco 1000 Series Integrated Services Routers)**: Cisco's Security and VPN Configuration Guide says: 'Starting release Cisco IOS XE 26.1 and later, Post-Quantum Cryptography can be configured only on the Cisco 8000 Series Secure Routers platforms in the autonomous mode.' The guide names no ISR. The end-of-sale notice for the select ISR 1100 products states no last release, and the other models this row answers for are still on sale; ISR 1000 models whose notice states a last release have their own end-of-life rows. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/security-vpn/security-vpn/m-pqc-ikev2.html)
