# Red Hat

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Operating systems.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/red-hat.csv](../data/vendors/red-hat.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Red Hat Enterprise Linux

- **TLS · X25519MLKEM768, SecP256r1MLKEM768**. Models: RHEL 10.1 and later (OpenSSL 3.5+, GnuTLS, NSS, Go). From 10.1. On by default. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use RHEL 10.1 or later and confirm with update-crypto-policies --show; test TLS 1.3 clients and middleboxes for hybrid key exchange before relying on it.
  **Claim check:** Red Hat's table marks TLS key exchange 'PQ-Ready' for RHEL 10.1+; the same page says PQC primitives are 'not yet validated under the fips provider' and customers 'must currently choose between FIPS compliance and PQC'.
  Vendor's wording: X25519MLKEM768 (x25519 + ML-KEM-768), TLS 1.3; SecP256r1MLKEM768 in FIPS mode
  Notes: DEFAULT crypto policy prefers hybrid key exchange; applications using OpenSSL, GnuTLS, NSS or Go negotiate it automatically. Page: PQC primitives not yet validated under the fips provider; strict FIPS mode restricts to classical or certified hybrid combinations such as Secp256r1MLKEM768. Cross-check (not this page): 10.1 blog https://www.redhat.com/en/blog/whats-new-post-quantum-cryptography-rhel-101 dated February 4, 2026. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhel) · [Announcement](https://www.redhat.com/en/blog/whats-new-post-quantum-cryptography-rhel-101) · [KB or guide](https://access.redhat.com/articles/7119430)
- **SSH · ML-KEM-768, mlkem768x25519-sha256, sntrup761x25519-sha512**. Models: RHEL 10.1 (OpenSSH 9.9). From 10.1. On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use RHEL 10.1 or later on both SSH client and server; on FIPS systems upgrade to RHEL 10.2 for the NIST-curve hybrids.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519); sntrup761x25519-sha512
  Notes: mlkem768x25519-sha256 preferred from 10.1. FIPS status inferred: the post says only two other ML-KEM hybrids are FIPS-compatible, from 10.2. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/advancing-post-quantum-capabilities-ssh-red-hat-enterprise-linux) · [KB or guide](https://access.redhat.com/articles/7119430)
- **SSH · ML-KEM-768, ML-KEM-1024**. Models: RHEL 10.2 (OpenSSH 9.9, FIPS mode). From 10.2. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: On FIPS-mode hosts use RHEL 10.2 and make sure the peer SSH implementation supports mlkem768nistp256-sha256 or mlkem1024nistp384-sha384.
  Vendor's wording: mlkem768nistp256-sha256; mlkem1024nistp384-sha384 (Red Hat downstream OpenSSH patches)
  Notes: Only two PQ SSH key exchanges are FIPS-compatible; upstream OpenSSH did not implement them, so peers must also be RHEL 10.2 or another implementation supporting them. Release notes: FIPS policy enables them if the peer supports and prefers them. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/advancing-post-quantum-capabilities-ssh-red-hat-enterprise-linux) · [KB or guide](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf)
- **SSH · ML-KEM-768, mlkem768x25519-sha256**. Models: RHEL 10.2 (libssh 0.12.0). From 10.2 (libssh 0.12.0). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade custom libssh-based servers to libssh 0.12.0 (RHEL 10.2) to prefer mlkem768x25519-sha256.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519)
  Notes: Custom libssh-based clients and servers prefer the ML-KEM hybrid by default in RHEL 10.2. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/advancing-post-quantum-capabilities-ssh-red-hat-enterprise-linux) · [KB or guide](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf)
- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, ML-DSA-44, ML-DSA-65, ML-DSA-87, SLH-DSA**. Models: RHEL 10.2 (OpenSSL 3.5, GnuTLS 3.8.10, NSS 3.124.0, Go 1.26). From 10.2. On by default. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use RHEL 10.2 for the fully supported PQC library set; in FIPS mode rely only on the SecP256r1MLKEM768 and SecP384r1MLKEM1024 hybrid groups.
  Vendor's wording: ML-KEM-512/768/1024; X25519MLKEM768; SecP256r1MLKEM768; SecP384r1MLKEM1024; ML-DSA-44/65/87; SLH-DSA (OpenSSL, all 12 parameter sets)
  Notes: Interop KB: PQC fully supported in 10.2 using IETF identifiers and file formats; PQC not in the fips provider, so only SecP256r1MLKEM768 and SecP384r1MLKEM1024 function in FIPS mode. Go 1.26 has a Go-native ML-KEM implementation. Announced date is KB update date. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/articles/7119430) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux)
- **TLS · ML-DSA**. Models: RHEL 10.1 and later. From 10.1. Opt-in: has to be turned on. Waiting on FIPS validation. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: To use PQC server authentication, issue ML-DSA certificates from a private CA and serve them alongside classical certificates for older clients.
  **Claim check:** 10.1 release notes say 'The FIPS cryptographic policy enables hybrid ML-KEM and pure ML-DSA', but Red Hat's interop KB says PQC is not in the fips provider and only the NIST-curve hybrid key exchanges work in FIPS mode, so pure ML-DSA is not usable there.
  Vendor's wording: ML-DSA (X.509 certificates and TLS signatures; OpenSSL 3.5+, GnuTLS, NSS)
  Notes: Status PQ-Capable. No public CA offers PQC certificates; private CA or self-signed ML-DSA certs work. FIPS use of ML-DSA unconfirmed: this page says PQC primitives are not yet FIPS-validated; cross-check 10.1 release notes (CERN mirror, https://linux.web.cern.ch/rhel/rhel10/Red\_Hat\_Enterprise\_Linux-10-10.1\_Release\_Notes-en-US.pdf) say the FIPS policy enables pure ML-DSA, while https://www.redhat.com/en/blog/road-to-quantum-safe-cryptography-red-hat-openshift says PQ signatures remain unavailable in FIPS mode. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhel) · [Announcement](https://www.redhat.com/en/blog/whats-new-post-quantum-cryptography-rhel-101) · [KB or guide](https://access.redhat.com/articles/7119430)
- **Data at rest**. Models: RHEL 10 / LUKS. From all RHEL versions. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Use AES-256 for LUKS volumes; no PQC migration action is needed for data at rest.
  **Claim check:** Red Hat's PQC page marks "Data storage (LUKS)" as "PQ-Ready" on all RHEL versions and lists data encryption at rest (AES-256 via LUKS) as out of scope because it is "already quantum-resistant". Its legend defines PQC-Ready as "Technologies that prefer and enable PQC algorithms by default, with no action required."
  Vendor's wording: AES-256 (LUKS), SHA-256/384/512 (symmetric/hash; not PQC)
  Notes: Red Hat treats symmetric encryption and hashing at current key strengths as already quantum-resistant; no PQC change needed.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **IPsec / IKEv2 · ML-KEM**. Models: RHEL 10.2 (libreswan IPsec). From 10.2. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use RHEL 10.2 libreswan for ML-KEM in the initial IKEv2 handshake and plan for classical protection on re-keys until Red Hat ships PQ re-keying.
  Vendor's wording: ML-KEM (variant not stated) in the IKEv2 initial handshake
  Notes: Status PQ-Capable (manual per-instance configuration). Only the initial handshake uses ML-KEM; no PQ re-keying. Page names libreswan; strongSwan not mentioned. Exact libreswan version and configuration syntax not on the page. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **TLS · hybrid-ML-KEM**. Models: RHEL 9.7 (OpenSSL 3.5, NSS). From 9.7. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: On RHEL 9.7 run update-crypto-policies --set DEFAULT:PQ to opt in to hybrid ML-KEM for OpenSSL and NSS applications.
  **Claim check:** Blog says hybrid ML-KEM works 'even in FIPS mode while using a certified module', but Red Hat's PQC page says PQC primitives are not yet validated under the fips provider, so only the classical ECDH part runs in the validated module.
  Vendor's wording: Hybrid ML-KEM key exchange (OpenSSL 3.5, NSS)
  Notes: Opt-in via crypto policies, not enabled by default. Hybrid ML-KEM can be used in FIPS mode while using a certified module. OpenSSH in 9.7 has no ML-KEM. FIPS: Red Hat says PQC primitives are not yet validated in the FIPS provider; the 9.7 release notes wording on FIPS use is unclear, so left unknown. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/prepare-post-quantum-future-rhel-97) · [KB or guide](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.7_Release_Notes-en-US.pdf)
- **SSH · ML-KEM-768, mlkem768x25519-sha256**. Models: RHEL 9.8 (OpenSSH 9.9). From 9.8. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: On RHEL 9.8 apply the PQ crypto-policy subpolicy (for example DEFAULT:PQ) to enable mlkem768x25519-sha256 in OpenSSH 9.9.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519)
  Notes: Enabled when the PQ system-wide cryptographic policy is used. Source is CERN mirror of Red Hat 9.8 release notes (docs.redhat.com could not be opened). Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.8_Release_Notes-en-US.pdf) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux)
- **TLS · hybrid-ML-KEM, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: RHEL 9.8 (GnuTLS 3.8.10). From 9.8. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: On RHEL 9.8 apply the PQ crypto-policy subpolicy to use hybrid ML-KEM and ML-DSA in GnuTLS applications.
  Vendor's wording: Hybrid ML-KEM; ML-DSA-44/65/87
  Notes: GnuTLS PQ support applies when the PQ subpolicy is applied. Cross-check (not this page): https://www.redhat.com/en/blog/road-to-quantum-safe-cryptography-red-hat-openshift says OpenSSL 3.5 and NSS were backported to RHEL 9.8, while the 9.7 blog https://www.redhat.com/en/blog/prepare-post-quantum-future-rhel-97 already describes OpenSSL 3.5 in 9.7: first-availability version inconsistent across Red Hat pages. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.8_Release_Notes-en-US.pdf) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux)
- **Other · ML-DSA-87**. Models: RHEL RPM package signing. From 10.1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Use RHEL 10.1 or later (RPM 6 / Sequoia-PGP) to verify the ML-DSA-87+Ed448 signature; older systems verify only RSA.
  Vendor's wording: ML-DSA-87 + Ed448 hybrid (OpenPGP v6 / RPM 6 header), alongside RSA
  Notes: First PQ-signed package was ipmitool-1.8.19-10.el10\_1. Systems without RPM 6/OpenPGP v6 support verify only the RSA signature. Red Hat says RHEL is the first major distribution to do this. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/whats-new-post-quantum-cryptography-rhel-101) · [KB or guide](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.7_Release_Notes-en-US.pdf)
- **Other · ML-DSA-65, ML-DSA-87**. Models: RHEL 10.2 podman-sequoia container image signing. From 10.2. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: On RHEL 10.2 install podman and podman-sequoia to sign and verify container images with ML-DSA-65+Ed25519 or ML-DSA-87+Ed448.
  **Claim check:** The CERN-hosted copy of the Red Hat Enterprise Linux 10.2 release notes says ML-DSA-65+Ed25519 and ML-DSA-87+Ed448 "meet the Commercial National Security Algorithm Suite (CNSA) 2.0 guidelines". Red Hat's OpenShift roadmap post says CNSA 2.0 mandates ML-DSA-87 and excludes ML-DSA-65.
  Vendor's wording: ML-DSA-65+Ed25519; ML-DSA-87+Ed448 (composite)
  Notes: After installing podman and podman-sequoia you can create and verify container image signatures with these schemes. Source is CERN mirror of the Red Hat 10.2 release notes. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf) · [Announcement](https://www.redhat.com/en/blog/rhel-102-and-98-intelligent-evolution-enterprise-linux)
- **Firmware signing**. Models: RHEL 10.2 fwupd 2.0.19. From 10.2 (fwupd 2.0.19). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: On RHEL 10.2 use fwupd 2.0.19 or later; check the fwupd upstream documentation for which PQC signature format applies to your devices.
  **Claim check:** The CERN-hosted copy of the Red Hat Enterprise Linux 10.2 release notes lists "post-quantum cryptography (PQC) signatures" among fwupd 2.0.19 additions without naming an algorithm or which devices use them.
  Vendor's wording: PQC signatures (algorithm not stated)
  Notes: Release notes list "post-quantum cryptography (PQC) signatures" among fwupd 2.0.19 additions without naming an algorithm or scope. Source is CERN mirror of Red Hat 10.2 release notes. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf)
- **Root of trust · ML-KEM, ML-DSA**. Models: RHEL 10.2 openCryptoki 3.26.0 (PKCS#11 EP11 and CCA tokens on IBM Z); IBM z17 and IBM z16 with CEX8P cryptographic card (EP11 token). From RHEL 10.2 (openCryptoki 3.26.0; also in RHEL 9.8). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in hardware. How to get it: software update.
  What to do: On RHEL 10.2 (or 9.8) use openCryptoki 3.26.0 with the EP11 token on a CEX8P card (firmware 9.6 or later on IBM z17, 8.39 or later on IBM z16) or the CCA token (CCA 8.4 or later) for IBM ML-DSA and ML-KEM keys.
  Vendor's wording: IBM-specific ML-DSA and ML-KEM key types and mechanisms (EP11, CCA and Soft tokens, p11sak)
  Notes: EP11 token needs an EP11 host library 4.2 or later and a CEX8P card with firmware 9.6 or later on IBM z17 or 8.39 or later on IBM z16; CCA token needs CCA 8.4 or later; Soft token needs OpenSSL 3.5 or later or an OQS-provider (software). Source is CERN mirror of the Red Hat 10.2 release notes. Performance: no throughput, CPS or handshake-cost figure published on this page. Performance: none published; implementation is hardware (CEX8P card) for EP11, software for the Soft token.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf) · [KB or guide](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.8_Release_Notes-en-US.pdf)

### Red Hat Directory Server

- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: 389-ds-base 3.2.0 (RHEL 10.2). From 10.2. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: software update.
  What to do: On RHEL 10.2 389-ds-base 3.2.0 you can install ML-DSA-44/65/87 TLS certificates on Directory Server.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 TLS certificates
  Notes: Release notes: Directory Server supports TLS certificates that use ML-DSA keys. Source is CERN mirror of Red Hat 10.2 release notes. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, third party](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf)

### Red Hat Certificate System

- **Other · ML-DSA**. Models: RHCS 11.0 (CA and OCSP signing). From RHCS 11.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Deploy Red Hat Certificate System 11.0 or later to issue ML-DSA certificates and sign OCSP responses; keep a parallel classical chain for RHEL 8 and 9 nodes.
  Vendor's wording: ML-DSA (all FIPS 204 parameter sets)
  Notes: Dual-chain model: parallel classical RSA/ECC and ML-DSA chains. Page says 11.0 released July 2026 alongside RHEL 10.2. Cross-check: press release https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux dated May 6, 2026 says 11.0 is available alongside RHEL, so the release date is inconsistent. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhcs) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: RHCS 11.0.1 (Key Recovery Authority). From RHCS 11.0.1. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange not stated. How to get it: software update.
  What to do: Upgrade to Red Hat Certificate System 11.0.1 for ML-KEM protection of KRA archived keys.
  Vendor's wording: ML-KEM-512/768/1024
  Notes: ML-KEM for KRA storage and transport key encapsulation; released August 2026 per page. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhcs)
- **TLS · ML-KEM, ML-DSA**. Models: RHCS 11.0 (EST enrollment over TLS). From RHCS 11.0 on RHEL 10.2. On by default. FIPS behavior not stated. Hybrid not stated. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run RHCS 11.0 on RHEL 10.2 so EST enrollment uses ML-KEM and accepts PQ public keys in CSRs.
  Vendor's wording: ML-KEM TLS handshake; ML-DSA public keys in CSRs
  Notes: EST endpoint relies on the RHEL 10.2 network stack for ML-KEM. Automated lifecycle transitions and zero-touch PQ provisioning are under active development. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhcs) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux)

### Red Hat OpenShift

- **TLS · X25519MLKEM768**. Models: OpenShift Container Platform control plane. From OpenShift 4.20. On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use OpenShift 4.20 or later (4.22 for default behavior) with matching Go versions on clients, and do not enable FIPS mode if you need ML-KEM.
  Vendor's wording: X25519MLKEM768 (x25519 + ML-KEM-768), TLS 1.3
  Notes: Page status is PQ-Capable (control plane) and says kube-apiserver natively supports it by default; etcd replication and API-to-etcd stay classical. FIPS mode: no support due to lack of NIST validated modules. Cross-check: https://www.redhat.com/en/blog/road-to-quantum-safe-cryptography-red-hat-openshift (September 21, 2026) says OpenShift 4.22 negotiates it by default. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/openshift) · [Announcement](https://www.redhat.com/en/blog/deeper-look-post-quantum-cryptography-support-red-hat-openshift-420-control-plane)
- **TLS · X25519MLKEM768**. Models: OpenShift ingress router (HAProxy) and web console. From all supported OpenShift versions. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Set the container crypto policy to DEFAULT:PQ on the OpenShift Ingress Controller to enable PQC key exchange; Red Hat expects it to be the default in OCP 5.0.
  Vendor's wording: X25519MLKEM768 via OpenSSL from RHEL 9 with DEFAULT:PQ
  Notes: Requires container crypto policy DEFAULT:PQ; page says this should be the default in OCP 5.0 (no date). Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/openshift)
- **TLS · X25519MLKEM768**. Models: OpenShift Service Mesh 3.3 (Envoy/ztunnel gateways and mTLS). From OpenShift Service Mesh 3.3 (supported on OCP 4.18 and above). Opt-in: has to be turned on. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Upgrade to OpenShift Service Mesh 3.3 and enable X25519MLKEM768 in the Istio resource; it does not work on FIPS-mode clusters.
  Notes: Must be configured explicitly in the Istio resource for gateways and in-mesh traffic. Not usable on clusters in FIPS mode. Cross-check: https://access.redhat.com/security/pqc/openshift lists mesh mTLS at OpenShift 4.21. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/openshift-service-mesh-33-adds-post-quantum-cryptography) · [KB or guide](https://access.redhat.com/security/pqc/openshift)
- **Other · ML-DSA**. Models: OpenShift CRI-O/Podman runtime image verification. From OpenShift 4.22. Opt-in: has to be turned on. Off in FIPS mode. Hybrid not stated. How to get it: software update.
  What to do: On OpenShift 4.22 verifying ML-DSA image signatures needs manual OpenPGP configuration; ClusterImagePolicy does not enforce PQC signatures yet.
  Vendor's wording: ML-DSA (OpenPGP, manual parsing)
  Notes: Page marks PQ-Capable (manual configuration) at 4.22 but says native runtime ML-DSA parsing is un-automated; ClusterImagePolicy Sigstore verification has no PQC support. No FIPS PQC support. Performance: no figure; page says large PQC signature payloads 'can cause timeout issues in admission webhooks'.
  [Source, vendor docs](https://access.redhat.com/security/pqc/openshift)

### Red Hat Ansible Automation Platform

- **SSH · X25519MLKEM768, NTRU-Prime**. Models: AAP managed-node connections (SSH). From OpenSSH 10.0 or later on control and managed nodes. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run OpenSSH 10.0 or later on both control and managed nodes so Ansible SSH sessions use ML-KEM by default.
  Vendor's wording: x25519 + ML-KEM-768 (OpenSSH 10.0+); sntrup761 + x25519 (OpenSSH 9.0-9.9)
  Notes: AAP inherits SSH algorithms from system OpenSSH. Page states PQ-Ready only for OpenSSH 10.0+; Cross-check: Red Hat 9.8 and 10.2 release notes (CERN mirrors) list OpenSSH 9.9 for RHEL 9.8 and 10, so check the actual OpenSSH version. No AAP version stated. Performance: no throughput, CPS or handshake-cost figure published on this page. sntrup761 + x25519 (OpenSSH 9.0-9.9 default) is NTRU Prime, not NIST-standardized.
  [Source, vendor docs](https://access.redhat.com/security/pqc/ansible)
- **Data at rest**. Models: Ansible Vault (local secrets). From all versions. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: No PQC action needed for Ansible Vault.
  **Claim check:** Labels local secret storage 'PQ-Ready' and Ansible Vault 'fully quantum safe', but that is symmetric crypto and hashing only; no PQC algorithm or PQ key exchange is involved.
  Vendor's wording: Symmetric crypto and hashing (not PQC)
  Notes: Red Hat states Ansible Vault is built entirely on symmetric crypto and hashing, so already quantum safe.
  [Source, vendor docs](https://access.redhat.com/security/pqc/ansible)

### Red Hat Quay

- **Other · ML-DSA**. Models: Red Hat Quay external CA trust. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: turn on a setting.
  What to do: Add your private ML-DSA CA as a custom root or intermediate CA in Quay if its certificates use standard PEM and OIDs recognized by OpenSSL/GnuTLS.
  Vendor's wording: ML-DSA certificates in standard PEM (via OpenSSL/GnuTLS in the container)
  Notes: Page status PQ-Capable: Quay can ingest PQC CA certificates in standard PEM format if the libraries recognize the OIDs. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/security/pqc/quay)

### Red Hat Subscription Management and CDN (hosted)

- **Management plane**. Models: subscription.rhsm.redhat.com and cdn.redhat.com. From Client RHEL 10.1+ (default) or RHEL 9.7+ with DEFAULT:PQ. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: software update.
  What to do: Use RHEL 10.1 or later (or 9.7+ with DEFAULT:PQ) for PQC key exchange to Red Hat subscription and CDN endpoints; older clients fall back to classical key exchange.
  Vendor's wording: Hybrid PQC key exchange in TLS
  Notes: Red Hat enabled hybrid PQ key exchange on these services on June 2, 2026; clients without PQ support fall back automatically. PQC certificates later, not included. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://access.redhat.com/articles/7139604)

## Planned or in preview

### Red Hat Enterprise Linux

- **TLS · ML-KEM-512, ML-KEM-768, ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: RHEL 10.0. From 10.0 (oqsprovider-0.8.0-5.el10 for OpenSSL). Preview (May 20, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: On RHEL 10.0 install crypto-policies-pq-preview and crypto-policies-scripts and run update-crypto-policies --set DEFAULT:TEST-PQ for testing only; upgrade to RHEL 10.1 or later for supported PQC.
  Vendor's wording: X25519MLKEM768; SecP256r1MLKEM768; SecP384r1MLKEM1024; ML-KEM-512/768/1024; ML-DSA-44/65/87 (OpenSSL via oqsprovider package)
  Notes: Technology Preview only in 10.0; enabled with crypto-policies-pq-preview and DEFAULT:TEST-PQ. This post says only ML-DSA is available for signatures in 10.0. Cross-check (not this page): interop KB https://access.redhat.com/articles/7119430 says oqsprovider also ships an early draft SLH-DSA that will not be supported later. Performance: no throughput, CPS or handshake-cost figure published on this page. Pre-standard: 10.0 PQC uses draft TLS hybrid identifiers and non-standard file formats (interop KB https://access.redhat.com/articles/7119430).
  [Source, vendor announcement](https://www.redhat.com/en/blog/post-quantum-cryptography-red-hat-enterprise-linux-10) · [KB or guide](https://access.redhat.com/articles/7119430)
- **SSH · ML-KEM-768, mlkem768x25519-sha256, sntrup761x25519-sha512**. Models: RHEL 10.0 (OpenSSH 9.9). From 10.0. Preview (May 20, 2025). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: On RHEL 10.0 apply DEFAULT:TEST-PQ to test ML-KEM SSH key exchange; move to RHEL 10.1 or later where it is the default.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519); sntrup761x25519-sha512 (NTRU Prime + X25519)
  Notes: Technology Preview in 10.0; TEST-PQ policy enables only ML-KEM, sntrup761 available but manually configured. Performance: no throughput, CPS or handshake-cost figure published on this page. sntrup761x25519-sha512 is NTRU Prime, not NIST-standardized (pre-standard-style KEM); mlkem768x25519-sha256 is the ML-KEM hybrid.
  [Source, vendor announcement](https://www.redhat.com/en/blog/post-quantum-cryptography-red-hat-enterprise-linux-10) · [KB or guide](https://access.redhat.com/articles/7119430)
- **IPsec / IKEv2**. Models: RHEL IPsec re-keying and PQ authentication (libreswan). From future release. Announced. FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: none announced.
  What to do: No PQC re-keying or authentication in IPsec yet; ask Red Hat for the target release.
  Vendor's wording: PQ re-keying; PQ authentication in IKEv2 (IETF draft)
  Notes: Re-keying with PQC is under development for a future release; no date. IKEv2 PQ authentication is in IETF development.
  [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **Secure boot**. Models: RHEL 10.2 image mode sealed images (bootc). From 10.2. Preview (May 20, 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: On RHEL 10.2 image mode, evaluate sealed images (Technology Preview) to sign images with your own Secure Boot keys; it is not stated to use PQC.
  **Claim check:** Presents sealed images under protection from 'future existential threats, such as quantum computing', but names no PQC signature algorithm (they use your own Secure Boot keys) and the feature is a Technology Preview.
  Vendor's wording: Customer Secure Boot keys; PQC algorithm not stated
  Notes: Technology Preview. Page does not state a PQC algorithm for sealed images; it describes signing images with your own secure boot keys. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/rhel-102-and-98-intelligent-evolution-enterprise-linux) · [Announcement](https://www.redhat.com/en/about/press-releases/red-hat-delivers-post-quantum-readiness-and-ai-powered-automation-latest-versions-red-hat-enterprise-linux) · [KB or guide](https://linux.web.cern.ch/rhel/rhel10/Red_Hat_Enterprise_Linux-10-10.2_Release_Notes-en-US.pdf)

### Red Hat OpenShift

- **TLS · ML-DSA**. Models: OpenShift ML-DSA certificates (server authentication, internal PKI). From first OpenShift release built on Go 1.27. Announced (September 21, 2026). FIPS behavior not stated. PQC only, no classical algorithm. How to get it: none announced.
  What to do: No ML-DSA certificates for OpenShift yet; inventory certificates now and plan dual-chain re-issuance when the Go 1.27 release arrives.
  Vendor's wording: ML-DSA (dual classical and ML-DSA certificate chains planned)
  Notes: Roadmap milestones only: Go 1.27 consumption, cert-manager and Sigstore/cosign ML-DSA support; no release date. Performance: no throughput or CPS figure; the roadmap post https://www.redhat.com/en/blog/road-to-quantum-safe-cryptography-red-hat-openshift gives only size figures (ML-DSA-65 1,952 and 3,309 bytes; ML-DSA-87 2,592 and 4,627 bytes).
  [Source, vendor announcement](https://www.redhat.com/en/blog/road-to-quantum-safe-cryptography-red-hat-openshift) · [KB or guide](https://access.redhat.com/security/pqc/openshift)

### Red Hat Quay

- **TLS · hybrid-ML-KEM**. Models: Red Hat Quay registry TLS (self-managed and Quay.io). From RHEL 10.1 or later (or RHEL 9.7+ with DEFAULT:PQ). Announced. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Run Red Hat Quay on RHEL 10.1 or later (or RHEL 9.7+ with DEFAULT:PQ) so registry TLS can negotiate hybrid ML-KEM.
  **Claim check:** Page says RHEL 10.1 enables hybrid ML-KEM TLS by default, but lists Quay's own TLS 1.3 capability as 'Under active development', so Quay itself is not shown to negotiate ML-KEM.
  Vendor's wording: Hybrid ML-KEM via host OS crypto
  Notes: Quay page status for TLS 1.3 is "under active development"; PQC depends on the underlying RHEL or OpenShift. No Quay version stated. Performance: no CPS figure; page says 'The increased size of ML-DSA signatures may impact overall storage requirements.'
  [Source, vendor docs](https://access.redhat.com/security/pqc/quay)

### Red Hat Satellite

- **Other · ML-DSA**. Models: Satellite 6.20 limited availability (RHEL 10, containerized). From Satellite 6.20 (limited availability, fresh install on RHEL 10). Preview (September 2, 2026). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: Register for the Satellite 6.20 limited availability program to test ML-DSA signed content on RHEL 10; general availability is planned for 2027.
  Vendor's wording: ML-DSA signed packages and repositories (sync, publish, promote)
  Notes: Limited availability planned for November 2026 via a registration program; general availability 2027. Whether LA actually shipped by December 3, 2026 not confirmed. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://redhat.com/en/blog/red-hat-satellite-620-limited-availability-early-access-containerized-management-and-post-quantum-cryptographic-enablement)

### Red Hat AI Enterprise

- **TLS · hybrid-ML-KEM**. Models: Red Hat AI Enterprise (OpenShift AI workloads). Announced (November 3, 2026). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Run Red Hat AI Enterprise on an OpenShift release with PQC TLS (4.20 or later) and RHEL CoreOS to inherit hybrid ML-KEM; plan for ML-DSA artifact signing later.
  **Claim check:** Blog says hybrid TLS is 'delivered' by inheritance from OpenShift, yet describes the library upgrade to hybrid ML-KEM in future tense ('will upgrade these connections') and gives no product version.
  Vendor's wording: Hybrid ML-KEM TLS inherited from OpenShift and RHEL CoreOS
  Notes: Blog says it inherits security posture from OpenShift and RHEL CoreOS; hybrid TLS is the base. ML-DSA signing of images and model artifacts is future work. Product and version not stated precisely. Performance: no figure; blog says ML-KEM brings 'slightly higher bandwidth overhead during the TLS handshakes' for parallel data-fetching processes.
  [Source, vendor announcement](https://www.redhat.com/en/blog/future-proofing-enterprise-ai-impact-post-quantum-cryptography-red-hat-ai-enterprise)

### Red Hat OpenStack Platform

- **Other · ML-KEM, ML-DSA**. Models: Red Hat OpenStack Services on OpenShift (Barbican, Keystone). Announced (August 25, 2026). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: none announced.
  What to do: Run OpenStack services on RHEL 10.x for hybrid ML-KEM TLS; ML-DSA key types in Barbican and Keystone are not yet shipped.
  Vendor's wording: ML-KEM and ML-DSA key types (planned); pyca/cryptography 49.0+
  Notes: Blog: Barbican gained EC key generation and Keystone configurable JWS (ES256/384/512, EdDSA) as crypto-agility steps; ML-DSA/ML-KEM key types are Phase 5, unblocked, no date. Post says OpenSSL 3.5 negotiates hybrid TLS key exchange (X25519MLKEM768) by default. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor announcement](https://www.redhat.com/en/blog/preparing-openstack-post-quantum-era-systematic-approach-crypto-agility)

## Can't be upgraded

- **Red Hat Enterprise Linux (RHEL 10 on x86-64-v1 and x86-64-v2 CPUs (RHEL 10 PQC defaults; RHEL 9.7 has opt-in PQC); x86-64-v1 and x86-64-v2 microarchitecture level CPUs)**: Not supported, per the vendor's own statement. Newer hardware is needed. RHEL 10 needs x86-64-v3 CPUs. On x86-64-v1 or v2 CPUs, stay on RHEL 9.7 or later and turn on hybrid ML-KEM key exchange with the DEFAULT:PQ crypto policy (https://access.redhat.com/articles/7139604); OpenSSH there has no ML-KEM key exchange. [Source, vendor docs](https://access.redhat.com/solutions/7066628) · [KB or guide](https://www.redhat.com/en/blog/prepare-post-quantum-future-rhel-97)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Red Hat Lightspeed

- **Crypto inventory**. Models: Red Hat Lightspeed cryptographic discovery and CBOMs. Announced (July 23, 2026). How to get it: none announced.
  What to do: No shipped Red Hat crypto-inventory feature yet; ask Red Hat when Lightspeed cryptographic discovery and CBOMs are available.
  Vendor's wording: n/a (inventory)
  Notes: Page says Lightspeed telemetry platforms are integrating cryptographic discovery and Red Hat will inform customers through CBOMs; no release date. Performance: no throughput, CPS or handshake-cost figure published on this page.
  [Source, vendor docs](https://www.redhat.com/en/resources/post-quantum-computing-strategy-detail)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Red Hat Enterprise Linux (strongSwan)**: Red Hat PQC page names IPsec/libreswan only and does not mention strongSwan. [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **Red Hat Enterprise Linux (RHEL 9.7 (OpenSSH 8.7))**: Blog states OpenSSH in 9.7 has no ML-KEM key exchange. Cross-check (RHEL 9.8 row, source K): 9.8 ships OpenSSH 9.9 with ML-KEM via the PQ subpolicy. Key exchange: not post-quantum ready. [Source, vendor announcement](https://www.redhat.com/en/blog/prepare-post-quantum-future-rhel-97) · [KB or guide](https://linux.web.cern.ch/rhel/rhel9/Red_Hat_Enterprise_Linux-9-9.8_Release_Notes-en-US.pdf)
- **Red Hat Enterprise Linux (RHEL 8 (8.x, final minor 8.10))**: Older release: the gear can update in place to a release with PQC. RHEL 8 is in Maintenance Support (full support ended 2024-05-31 per the lifecycle data). The errata policy says no new functionality in the Maintenance Support Phase, and RHEL 8 is ELCP-eligible only for 8.10 (errata only). Cross-check (not this page): https://www.redhat.com/en/blog/prepare-post-quantum-future-rhel-97 says the new cryptographic algorithms cannot be backported to earlier versions of most software. Red Hat PQC status page lists RHEL 9.7+ and RHEL 10 only. Row converted from none-found on December 3, 2026. [Source, vendor docs](https://access.redhat.com/support/policy/updates/errata) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Enterprise%20Linux)
- **Red Hat Enterprise Linux (RHEL Secure Boot chain (UEFI, shim, GRUB2, kernel))**: Red Hat lists PQC for the Secure Boot chain (UEFI firmware, shim, GRUB2, kernel) as under active development; no ML-DSA or LMS availability or date. Cross-check: https://www.redhat.com/en/resources/post-quantum-computing-strategy-detail advises to enable PQ secure boot as soon as it is available. [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **Red Hat Enterprise Linux (RHEL kernel module signing; LMS/XMSS)**: Page names kernel module tampering as a threat but lists no PQC capability for kernel module signing, LMS or XMSS; nothing found on any Red Hat page read. [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **Red Hat Enterprise Linux (RHEL IdM / Kerberos (RHEL 10))**: IdM replication and admin traffic is protected against HNDL via ML-KEM TLS/SSH wrappers on RHEL 10; Kerberos PQ token/ticket signing is in IETF standardization. [Source, vendor docs](https://access.redhat.com/security/pqc/rhel)
- **Red Hat Enterprise Linux (RHEL OpenSSH host/user keys and GSSAPI key exchange)**: Red Hat is working on standardizing GSSAPI key exchange with hybrid PQC and watching ML-DSA SSH key drafts; nothing shipped. [Source, vendor announcement](https://www.redhat.com/en/blog/advancing-post-quantum-capabilities-ssh-red-hat-enterprise-linux)
- **Red Hat Enterprise Linux (RHEL FIPS provider (OpenSSL 3.5 FIPS 140-3))**: Red Hat says PQC primitives are not yet validated under the fips provider modules and FIPS 140-3 validation is in progress; CMVP certificate listing on csrc.nist.gov was not checked. [Source, vendor docs](https://access.redhat.com/security/pqc/rhel) · [KB or guide](https://access.redhat.com/articles/7119430)
- **Red Hat Enterprise Linux (RHEL for Edge (image mode / bootc))**: No RHEL for Edge specific PQC page found. Only RHEL 10.2 and 9.8 image mode sealed images (Technology Preview) are described. [Source, vendor announcement](https://www.redhat.com/en/blog/rhel-102-and-98-intelligent-evolution-enterprise-linux)
- **Red Hat OpenShift (OpenShift etcd (in transit) and OVS-IPsec node-to-node)**: etcd peer and API-to-etcd TLS use classical key exchange; OVS-IPsec/Libreswan does not yet offer PQC key exchange. Both under development. Key exchange: not post-quantum ready. Claim check: Page intro says OpenShift protects 'internal control plane traffic' against quantum-era threats, yet it also says etcd and OVS-IPsec traffic still use classical key exchange (OVS-IPsec 'does not yet offer PQC key exchange'). [Source, vendor docs](https://access.redhat.com/security/pqc/openshift)
- **Red Hat Ansible Automation Platform (AAP web UI and REST API (nginx/Apache TLS))**: PQC status for the web UI and API is inherited from the web server, RHEL or OpenShift terminating TLS; AAP page marks it under active development. [Source, vendor docs](https://access.redhat.com/security/pqc/ansible)
- **Red Hat Ansible Automation Platform (AAP automation mesh (Receptor mTLS))**: Receptor mandates TLS 1.3 and needs Go 1.23+; PQC mTLS waits on a Go release with ML-DSA support (Go 1.27). [Source, vendor docs](https://access.redhat.com/security/pqc/ansible)
- **Red Hat Ansible Automation Platform (Automation Hub content signing (Pulp))**: Signing uses customer-supplied scripts, Red Hat templates default to GPG; AAP tracks upstream PQC work. [Source, vendor docs](https://access.redhat.com/security/pqc/ansible)
- **Red Hat Quay (Red Hat Quay image signing (Cosign) and Red Hat Trusted Artifact Signer)**: Go-based tooling (Cosign, RHTAS, OpenShift pipelines) lacks native ML-DSA; page anticipates it with the RHEL 11 cycle around 2028. [Source, vendor docs](https://access.redhat.com/security/pqc/quay)
- **Red Hat Quay (Red Hat Quay authentication (JWT) and Clair vulnerability feeds)**: JWT signatures and the signed (TUF) vulnerability database are not quantum safe yet; IETF/OpenID work on ML-DSA is in drafting. [Source, vendor docs](https://access.redhat.com/security/pqc/quay)
- **Red Hat Satellite (Satellite 6.16, 6.18 and 6.19 (supported versions before 6.20))**: Red Hat 6.20 announcement: first Satellite release with PQC (limited availability, fresh install on RHEL 10); in-place upgrade guidance planned for 2027 GA. Lifecycle data: 6.19 and 6.18 Maintenance Support, 6.16 in extended update support to 2027-05-31. Red Hat 6.19 docs on docs.redhat.com could not be opened. [Source, vendor announcement](https://redhat.com/en/blog/red-hat-satellite-620-limited-availability-early-access-containerized-management-and-post-quantum-cryptographic-enablement) · [KB or guide](https://access.redhat.com/support/policy/updates/satellite)
- **Red Hat Enterprise Linux AI (RHEL AI)**: The Red Hat PQC portfolio page lists RHEL, OpenShift, Ansible Automation Platform, Quay and Certificate System only; no RHEL AI PQC page found. [Source, vendor docs](https://access.redhat.com/security/pqc)
- **Red Hat Ceph Storage (Red Hat Ceph Storage)**: Not listed on the Red Hat PQC portfolio page (RHEL, OpenShift, AAP, Quay, Certificate System only); no PQC page found. [Source, vendor docs](https://access.redhat.com/security/pqc)
- **Red Hat OpenShift Data Foundation (OpenShift Data Foundation)**: Not listed on the Red Hat PQC portfolio page (RHEL, OpenShift, AAP, Quay, Certificate System only); no PQC page found. [Source, vendor docs](https://access.redhat.com/security/pqc)
- **Red Hat Advanced Cluster Security / Advanced Cluster Management (Advanced Cluster Security for Kubernetes; Advanced Cluster Management for Kubernetes)**: Not listed on the Red Hat PQC portfolio page (RHEL, OpenShift, AAP, Quay, Certificate System only); no PQC page found. [Source, vendor docs](https://access.redhat.com/security/pqc)
- **Red Hat Enterprise Linux (RHEL 7 (all minor releases, ELS add-on))**: Older release: the gear can update in place to a release with PQC. Maintenance support ended 2024-06-30 and the ELS add-on runs to 2029-05-31 per the lifecycle data; ELS start date June 30, 2024 per the legacy page. Red Hat PQC pages list RHEL 9.7+ and RHEL 10 only; no RHEL 7 PQC statement. [Source, vendor docs](https://access.redhat.com/support/policy/updates/errata_legacy) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Enterprise%20Linux%20Legacy%20Offerings)
- **Red Hat Enterprise Linux (RHEL 6 and earlier (RHEL 6 ELS Long-Life; RHEL 5 and earlier retired))**: Older release: the gear can update in place to a release with PQC. RHEL 6 gets renewable annual ELS Long-Life terms (errata only). Retired life cycle dates article lists RHEL 5 ELS ended November 30, 2020 and RHEL 6 ELS ended June 30, 2024; RHEL 5 and earlier are in Extended Life Phase. [Source, vendor docs](https://access.redhat.com/support/policy/updates/errata_legacy) · [KB or guide](https://access.redhat.com/articles/4038291)
- **Red Hat Enterprise Linux (RHEL 9.0 through 9.6 (EUS, ELCP and retired minor streams))**: Errata policy table: Software Enhancements are Yes in Full Support, No in Maintenance Support and No in ELCP + LL; ELCP-eligible RHEL 9 minors are 9.2, 9.4, 9.6, 9.8, 9.10. Red Hat PQC page lists RHEL 9.7+ as the first PQC release. Retired dates article: 9.0 EUS ended May 31, 2024; 9.1 retired May 31, 2023; 9.3 retired Apr 30, 2024. Not marked not-supported: customers can still update out of this stream to 9.7 or later; the row records that these older streams get no new functionality. [Source, vendor docs](https://access.redhat.com/support/policy/updates/errata) · [KB or guide](https://access.redhat.com/articles/4038291)
- **Red Hat OpenShift (OpenShift Container Platform 4.17, 4.15, 4.13, 4.11 and earlier (End of life))**: Older release: the gear can update in place to a release with PQC. Lifecycle data (access.redhat.com product-life-cycles) lists 4.17, 4.15, 4.13, 4.11 and every earlier 4.x as End of life. Red Hat PQC page: control-plane hybrid ML-KEM from OpenShift 4.20. [Source, vendor docs](https://access.redhat.com/support/policy/updates/openshift) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20OpenShift%20Container%20Platform)
- **Red Hat OpenShift (OpenShift Container Platform 4.12, 4.14, 4.16, 4.18 and 4.19 (supported, before 4.20))**: Red Hat PQC page lists control-plane PQC from OpenShift 4.20; the ingress router is PQ-Capable on all supported versions with DEFAULT:PQ set manually. Lifecycle data: 4.12, 4.14, 4.16 and 4.18 in Extended Support, 4.19 in Maintenance Support. Red Hat does not state these versions will never get it. [Source, vendor docs](https://access.redhat.com/security/pqc/openshift) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20OpenShift%20Container%20Platform)
- **Red Hat Ansible Automation Platform (Ansible Automation Platform 2.3 and earlier (End of life))**: Older release: the product can update in place; the sources do not say whether a newer release has PQC. Lifecycle data lists AAP 2.3, 2.2, 2.1, 2.0 and 1.2 as End of life (2.3 maintenance support 2 ended 2024-05-31). AAP PQC for SSH depends on OpenSSH 10.0+ on the nodes, not an AAP version. [Source, vendor docs](https://access.redhat.com/support/policy/updates/ansible-automation-platform) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Ansible%20Automation%20Platform)
- **Red Hat Satellite (Satellite 6.17, 6.15 and all earlier versions (End of life))**: Older release: the gear can update in place to a release with PQC. Lifecycle data lists 6.17, 6.15 and every earlier version as End of life; 6.16 is in extended update support to 2027-05-31. PQC arrives in Satellite 6.20 limited availability. [Source, vendor docs](https://access.redhat.com/support/policy/updates/satellite) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Satellite%20Server)
- **Red Hat Certificate System (Red Hat Certificate System 9 and earlier (End of life))**: Older release: the gear can update in place to a release with PQC. Lifecycle data lists RHCS 9 (maintenance ended 2021-05-31), 8, 7.3 and 7.2 as End of life. ML-DSA/ML-KEM arrive in RHCS 11.0 and 11.0.1. [Source, vendor docs](https://access.redhat.com/support/policy/updates/certificate) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Certificate%20System)
- **Red Hat Certificate System (Red Hat Certificate System 10 (supported, before 11))**: Lifecycle data: RHCS 10 is in Maintenance Support to 2029-05-31. Red Hat does not say whether RHCS 10 will get ML-DSA. [Source, vendor docs](https://access.redhat.com/security/pqc/rhcs) · [KB or guide](https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20Certificate%20System)
