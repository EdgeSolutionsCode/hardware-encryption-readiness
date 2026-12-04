# Nokia

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Networking. Scope: Nokia IP routers and optical networking.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/nokia.csv](../data/vendors/nokia.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

Checking a specific model or part number? See [Nokia part numbers](nokia-part-numbers.md).

## Available now

### SR OS (IP routers)

- **SSH · ML-KEM-768, mlkem768x25519-sha256**. Models: 7750 SR; 7450 ESS; 7950 XRS; VSR (command reference lists Platforms: All). From 26.7.R1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to SR OS 26.7 or later; if you have a custom ssh server-kex-list-v2 or client-kex-list-v2, add mlkem768x25519-sha256 at the lowest index and remove the classical groups once peers support it.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519 hybrid) SSHv2 key exchange, server and client
  Notes: Listed first in the hard-coded default KEX list used when no KEX list is configured. As soon as any KEX entry is configured SR OS drops the default list, so nodes with a custom list must add mlkem768x25519-sha256 themselves. Appears in 26.7 and 26.10 docs; 25.3, 25.7, 25.10 and 26.3 security pages do not contain it. Release notes are gated so exact introduction release not confirmed. Agility rating inferred (SR OS software feature, configurable list); Nokia does not state it. Only lattice KEM offered, no non-lattice option. Also lists classical ecdh and diffie-hellman groups, so an unconfigured peer may negotiate classical. This is the first release whose documentation shows it. The 26.3 documentation does not.
  [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7x50-shared/system-management/security-system-management.html) · [KB or guide](https://documentation.nokia.com/sr/26-10/7750-sr/books/md-cli-command-reference/system-system_0.html)
- **TLS · ML-KEM-1024, ML-DSA-87**. Models: 7750 SR; 7450 ESS; 7950 XRS; VSR (command reference lists Platforms: All). From 26.7.R1. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Upgrade to SR OS 26.7 or later, then create TLS 1.3 server/client profiles whose group list is tls-ml-kem1024 and signature list is tls-ml-dsa87, and test against each peer before making it the only option.
  Vendor's wording: TLS 1.3 only: group ML-KEM-1024 (tls-ml-kem1024), signature ML-DSA-87 (tls-ml-dsa87), cipher TLS-AES-256-GCM-SHA384; server and client profiles
  Notes: Docs section 'Post-Quantum Cryptography for Transport Layer Security'. The only documented PQ key-exchange group is stand-alone ML-KEM-1024; no hybrid X25519+ML-KEM group is listed. Nokia advises that for full PQC mode only the PQC algorithms be enabled in the cipher, group and signature lists, which will not interoperate with peers lacking ML-KEM-1024 and ML-DSA-87. Page does not say which applications (gRPC, syslog, LDAP, RADIUS/TACACS+ over TLS) honor it beyond 'server and client configurations'. Not in 26.3 docs. Lattice only, no non-lattice alternative documented. Agility rating inferred; Nokia does not state it. This is the first release whose documentation shows it. The 26.3 documentation does not.
  [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7x50-shared/system-management/transport-layer-security.html) · [KB or guide](https://documentation.nokia.com/sr/26-10/7750-sr/books/md-cli-command-reference/system-system_0.html)

### SR OS IPsec (ISA / VSR)

- **IPsec / IKEv2 · PPK**. Models: 7750 SR and 7450 ESS with MS-ISA2 or ESA-VM tunnel groups; VSR. From 24.10.R1. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. How to get it: turn on a setting.
  What to do: Upgrade to SR OS 24.10 or later, provision a high-entropy PPK out of band on both peers and set ppk-required; this is not ML-KEM, so treat it as a stopgap.
  **Claim check:** Nokia's application note is titled 'IPsec quantum-safe cryptography', but the shipping feature is RFC 8784 PPK (symmetric pre-shared secret); ML-KEM is only described as something that 'can be implemented'.
  Vendor's wording: IKEv2 Post-quantum Pre-Shared Key (PPK, RFC 8784) mixed into key derivation alongside classical DH/ECDH
  Notes: Config: configure ipsec ppk-list, reference it in tunnel-template or ipsec-tunnel key-exchange dynamic ppk, optional ppk-required under ike-policy ike-version-2. Doc states traffic before the first IKE\_SA rekey is not protected by the PPK and protection depends on the PPK having enough entropy. PPK is mixed with classical DH output, but it is a symmetric pre-shared secret, not a KEM; no ML-KEM. Doc says IPsec features are supported on the 7750 SR, 7450 ESS and VSR. The 24.7 IP tunnels page has no PPK text; 24.10 and later releases do.
  [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7750-sr/books/ms-isa-esa/ip-tunnels.html) · [Announcement](https://www.nokia.com/asset/f/174280)

### 7705 SAR (TLS)

- **TLS**. Models: 7705 SAR-8; 7705 SAR-X; 7705 SAR-Ax; 7705 SAR-Hc; 7705 SAR-Wx. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Ask Nokia which 7705 SAR release and which TLS services carry the PQC the data sheet lists, and which key exchange it uses.
  **Claim check:** The 7705 SAR Release 26 data sheet says 'TLS 1.3 with PQC' and 'PQC algorithms supported' without naming an algorithm, a service or a release.
  Vendor's wording: not named; the data sheet says 'TLS 1.3 with PQC'
  Notes: Nokia's 7705 SAR Release 26 data sheet (document code CID162833, October 2026) lists 'Transport layer security (TLS 1.2, TLS 1.3 with PQC)' and 'PQC algorithms supported' under Security, for the 7705 SAR-8, SAR-X, SAR-Ax, SAR-Hc and SAR-Wx it covers. It names no algorithm, no service that uses TLS and no minimum release, and no public page ties a 7705 SAR release to a model.
  [Source, vendor docs](https://www.nokia.com/asset/162833/)

### SR OS ANYsec

- **MACsec**. Models: 7750 SR-1; 7750 SR-1 (FP5); 7750 SR-12e; 7750 SR-s; Nokia FP5 chipset encryption engine. From 23.3.R1 (anysec mka-over-ip); anysec mpls context 26.3.R1. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Use ANYsec only on the listed FP5-based 7750 SR models, distribute 256-bit PSKs out of band or from the 1830 SMS, and ask Nokia whether a PQ key agreement will reach FP5 hardware.
  **Claim check:** Nokia describes ANYsec as 'quantum-safe' network cryptography. Its documentation lists symmetric AES data-path ciphers with MKA key agreement from pre-shared keys and documents no ML-KEM or other post-quantum key agreement.
  Vendor's wording: MACsec/MKA key agreement from configured pre-shared keys (CAK/CKN) with CMAC-AES-128/256; data path GCM-AES-128/256 with XPN; keys can come from 1830 SMS or on-router generation
  Notes: Inferred from absence: no KEM or PQ key agreement is documented. The data path is the FP5 MACsec engine; SAKs are distributed by MKA protected with a pre-shared key, so quantum resistance depends on how strong the PSK is and how it is delivered. Platform list is the Platforms line of the 26.10 anysec command reference. Hardware-bound rating covers the AES data path; Nokia does not state whether key agreement can later change by software.
  [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7750-sr/books/segment-routing-pce-user/anysec.html) · [Announcement](https://www.nokia.com/asset/i/210676/) · [KB or guide](https://documentation.nokia.com/sr/26-10/7750-sr/books/md-cli-command-reference/anysec-anysec_0.html)

### ANYsec on other Nokia routers

- **MACsec**. Models: 7250 IXR; 7705 SAR; 7730 SXR; 7750 SR (series named in application note). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Confirm the exact model and release with Nokia before relying on ANYsec; the series-level claim is broader than the documented per-model list.
  **Claim check:** Calls ANYsec 'quantum-safe' for whole product series, but the documented model list is narrower and the key agreement is pre-shared-key based, not ML-KEM.
  Vendor's wording: ANYsec/MACsec symmetric cryptography with 'quantum-safe key entropy, strength and distribution'; GCM-AES-128/256
  Notes: Application note (PDF created June 2026) claims ANYsec across the whole 7250 IXR, 7705 SAR, 7730 SXR and 7750 SR series. Per-model support is verifiable only for the four 7750 SR platforms in SR OS 26.10; the SR Linux MACsec page does not mention ANYsec. Key sources are 'classical and quantum physics' per the note: PSKs or QKD, not a KEM.
  [Source, vendor docs](https://www.nokia.com/asset/i/210676/) · [KB or guide](https://documentation.nokia.com/sr/26-10/7750-sr/books/segment-routing-pce-user/anysec.html)

### Nokia Quantum-Safe Networks optical (1830)

- **Other · QKD**. Models: 1830 PSS / PSS-x encrypting transponders under 1830 SMS key control; Encrypting transponder cards listed in 1830 SMS datasheet; 11QPEN4E; S13X100E; S13X400E; 2UC400E; 2UC1TE; S6AD600E (card codes as printed in the SMS datasheet). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Use the listed encrypting cards with the 1830 SMS, keep keys 256-bit, and ask Nokia for any ML-KEM key-establishment plan; other PSS cards are not listed as encrypting.
  **Claim check:** Nokia's Quantum-Safe Networks material describes symmetric AES-256 with centrally generated pre-shared keys or QKD. The documentation lists no ML-KEM or other post-quantum key encapsulation.
  Vendor's wording: AES-256 line encryption; keys generated by 1830 SMS (hardware random source) and pre-shared to encryption engines, or sourced from QKD
  Notes: Inferred from absence: Nokia's optical page: keys 'are pre-shared to encryption engines across the network in a centralized, symmetric architecture' on 'select interfaces' of 1830 PSS/PSS-x and PSI. No ML-KEM, ML-DSA or other PQC algorithm appears in the SMS datasheet (Feb 2026), the secure optical page, or the PSS datasheets. KDDI demonstration (Feb 23, 2026) used 1830 PSS C+L with 1830 SMS. Datasheet also lists 1830 PSD-2 and 9500 MPR (Wavence 20A secure mode) as interworking. No FSP 3000 or PSE-V line-encryption page was found on nokia.com.
  [Source, vendor docs](https://www.nokia.com/asset/f/200458) · [Announcement](https://www.nokia.com/newsroom/nokia-and-kddi-demonstrate-quantum-safe-optical-transport-for-secure-ai-and-data-center-infrastructure/) · [KB or guide](https://www.nokia.com/optical-networks/secure-optical-transport/)
- **Other · QKD**. Models: 1830 PSI-M encrypting transponders; DA2C4E; DFC12E; SFM6E (card codes as printed in the SMS datasheet). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Same as PSS: symmetric AES-256 only; ask Nokia whether a PQ key exchange will reach these cards.
  **Claim check:** Nokia's datasheet describes symmetric AES-256 keys from the 1830 SMS or QKD, as on the 1830 PSS row, and lists no ML-KEM.
  Vendor's wording: AES-256 line encryption with 1830 SMS keys or QKD
  Notes: Inferred from absence: listed under 'Encryption hardware interworking' for the 1830 SMS. Same symmetric-key model; no PQC algorithm in the datasheet.
  [Source, vendor docs](https://www.nokia.com/asset/f/200458) · [KB or guide](https://www.nokia.com/optical-networks/secure-optical-transport/)
- **Other**. Models: 1830 PSS-HC (High Capacity); 4CP4T8 PSE-6s-based transponder/muxponder. Default not stated. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Order the 4CP4T8 card for encrypted services on PSS-HC; ask Nokia about PQ key distribution.
  **Claim check:** QSN label on PSS-HC refers to symmetric encryption and key distribution; no PQC key encapsulation is stated.
  Vendor's wording: L1 encryption (algorithm not stated on datasheet), part of QSN solution
  Notes: Inferred from absence: the datasheet (PDF created May 2026) Security line: 'L1 encryption on 4CP4T8 PSE-6s-based transponder/muxponder; Part of Nokia quantum-safe networking (QSN) solution'. The 16CP12T8 and 42P800 cards on the same datasheet are not listed as encrypting (stated by omission). PSS-4II/8/16II/32 datasheet (PDF created July 2026) says 'certified AES-256 encryption and flexible key distribution'; no PQC algorithm named.
  [Source, vendor docs](https://www.nokia.com/asset/i/215113/) · [KB or guide](https://www.nokia.com/optical-networks/secure-optical-transport/)
- **Other · QKD**. Models: 1830 SMS (Security Management Server) and QKD mediation. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Key exchange: not post-quantum ready. Runs in hardware. How to get it: not stated.
  What to do: Use SMS as the key source for Nokia optical and router encryption; do not read it as ML-KEM key establishment.
  **Claim check:** Nokia's optical page calls this 'the presently available, quantum-safe solution on the market'; the keys are symmetric and centrally distributed, with no post-quantum KEM.
  Vendor's wording: Centralized symmetric key generation and rotation for optical (OTNsec), MACsec and ANYsec; QKD key relay through 'ETSI GS14 extension REST-based API' (datasheet wording)
  Notes: 2RU appliance, Common Criteria EAL4+/ANSSI QR, libraries 'FIPS 140.3 L1 user affirmations'. Reverts automatically to classic SMS-generated keys if QKD fails. Brief (May 2024) says SMS key size can be reconfigured. No PQC KEM listed.
  [Source, vendor docs](https://www.nokia.com/asset/f/200458) · [KB or guide](https://www.nokia.com/optical-networks/secure-optical-transport/)

## Planned or in preview

### SR OS IPsec (ISA / VSR)

- **IPsec / IKEv2 · hybrid-ML-KEM, ML-DSA, SLH-DSA**. Models: 7750 SR; 7705 SAR; Virtualized Service Router (named in Nokia application note). Announced (2026-01-28 (Nokia blog: 'nearly ready'; no release or date given)). FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Ask Nokia for the SR OS release that ships ML-KEM IKEv2; until then use PPK (RFC 8784) or route PQ-sensitive traffic over TLS or SSH on 26.7 or later.
  **Claim check:** The Nokia application note title says 'quantum-safe' IPsec. SR OS documentation through 26.10 does not list ML-KEM IKEv2.
  Vendor's wording: Hybrid ML-KEM + classical (ECDH) IKEv2 key exchange (RFC 9370 multiple key exchanges); ML-DSA / SLH-DSA authentication under study
  Notes: Application note: ML-KEM 'can be implemented in a hybrid mode'; Nokia 'is committed to providing' it and 'will migrate' once standards mature. Blog (Jan 28, 2026, power-utility ICCP topic, no product named) says the RFC 9370 solution 'is nearly ready'. SR OS IP tunnels pages for 25.10, 26.7 and 26.10 contain no ML-KEM, mlkem or RFC 9370 text. ML-KEM IKEv2 key exchange is not shipping today. PKI (certificate) authentication PQC is described as longer term.
  [Source, vendor docs](https://www.nokia.com/asset/f/174280) · [Announcement](https://www.nokia.com/blog/shield-iccp-communications-from-quantum-threats-with-ipsec/)

### Nokia Quantum-Safe Networks optical (1830)

- **Other**. Models: 1830 PSS / PSI / SMS (PQC key establishment). Announced (target: when standards ratified (statement in QSN solution brief PDF dated May 2024; no date given)). FIPS behavior not stated. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: none announced.
  What to do: Ask Nokia whether and when optical encryption key establishment will use ML-KEM; today it does not.
  **Claim check:** Nokia's document says 'The solution will also integrate Post-Quantum Cryptography (PQC) once the standards evolve and become ratified.' NIST finalized ML-KEM (FIPS 203) in August 2024.
  Vendor's wording: PQC keys 'once the standards evolve and become ratified'
  Notes: Brief: 'The solution will also integrate Post-Quantum Cryptography (PQC) once the standards evolve and become ratified.' NIST finalized ML-KEM (FIPS 203) in Aug 2024, after that brief; No later Nokia optical statement or release naming ML-KEM was found. Nokia white paper 'The road to quantum-safe networks' (May 2025) says implementations should be 'able to accommodate new or updated algorithms without ... hardware swaps' (agility principle, not a product commitment).
  [Source, vendor docs](https://www.nokia.com/asset/f/213993/) · [Announcement](https://www.nokia.com/asset/f/214685)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **SR OS (IP routers) (7750 SR; 7450 ESS; 7950 XRS; VSR)**: The SR OS 25.3, 25.7, 25.10 and 26.3 TLS and security pages contain no ML-KEM, ML-DSA or mlkem768x25519 text. This is an absence of documentation, not a vendor 'will not get it' statement; the fix is a software release. The cited URL is the 25.10 TLS page, which shows no PQC section. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/sr/25-10/7x50-shared/system-management/transport-layer-security.html)
- **SR OS IPsec (ISA / VSR) (7950 XRS; 7250 IXR; 7210 SAS (IPsec ISA features))**: Nokia's IP tunnels page states 'IPsec features are supported on the 7750 SR, 7450 ESS, and VSR' and the tunnel groups use MS-ISA2 or ESA-VM. These other platforms are not named for ISA IPsec; absence is not an explicit 'will not get it' statement. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7750-sr/books/ms-isa-esa/ip-tunnels.html)
- **7705 SAR (IPsec) (7705 SAR series (incl. 7705 SAR Gen 2 hub platforms))**: Application note places the IPsec solution on 7705 SAR and calls the 7705 SAR Gen 2 the high-performance hub; it gives no per-release PQC detail for SAR. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.nokia.com/asset/f/174280) · [Announcement](https://www.nokia.com/blog/shield-iccp-communications-from-quantum-threats-with-ipsec/)
- **SR OS ANYsec (7750 SR platforms other than SR-1, SR-1 (FP5), SR-12e, SR-s (any without the FP5 chipset); pre-FP5 or non-listed)**: Inferred, not an explicit vendor sentence: the 26.10 ANYsec guide says ANYsec uses 'the encryption engine in the Nokia FP5 chipset' and the command reference lists only four platforms. Nokia's ANYsec guide and command reference give no per-IOM or per-card exclusion list. The guide also says Flex-E is not supported with ANYsec and, when ANYsec is on network ports, MACsec is only supported on access ports. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/sr/26-10/7750-sr/books/segment-routing-pce-user/anysec.html) · [KB or guide](https://documentation.nokia.com/sr/26-10/7750-sr/books/md-cli-command-reference/anysec-anysec_0.html)
- **SR Linux MACsec (data-center switches) (7250 IXR-6e; 7250 IXR-10e (incl. mixed system); 7250 IXR-X1b; 7250 IXR-X3b; 7250 IXR-X4; 7250 IXR-18e; 7250 IXR Gen 2c+ / Gen 3 for subinterface MACsec)**: Classical MACsec ships; the SR Linux 26.7 and 26.10 MACsec pages contain no quantum or post-quantum text. The 26.7 supported-platform list also names 7730 SXR-1-32D; the 26.10 list omits it, cause not stated. 7220 IXR and 7215 IXS are not on either list. SR Linux release notes require a Nokia sign-in. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/srlinux/26-10/books/config-basics/macsec.html)
- **SR Linux MACsec (data-center switches) (7250 IXR platforms other than Gen 2c+ and Gen 3 (subinterface and LAG-subinterface MACsec); 7250 IXR before Gen 2c+)**: Page: 'MACsec on subinterfaces is supported on 7250 IXR Gen 2c+ and 7250 IXR Gen 3 platforms'; LAG subinterfaces only on Gen 2c+ and Gen 3 'excluding mixed systems'. A classical-MACsec limit, listed because it shows hardware-generation splits inside the SR Linux platform list; it is not a PQC statement. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/srlinux/26-10/books/config-basics/macsec.html)
- **SR Linux management plane (7250 IXR; 7220 IXR; 7730 SXR; 7215 IXS (SR Linux))**: 26.7 and 26.10 management-servers and 26.7 securing-access pages contain no ML-KEM, mlkem, kyber or quantum text. No Nokia SR Linux page stating SSH key-exchange algorithms was found. Release notes are gated. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/srlinux/26-10/books/config-basics/management-servers.html)
- **7210 SAS MACsec (7210 SAS-K 2F6C4T ETR; 7210 SAS-K 3SFP+ 8C; 7210 SAS-Dxp 24p (4 ports))**: No PQC text in the 7210 SAS interface guide. Dxp 24p MACsec is on ports 1/1/17-1/1/20 only; per-VLAN MACsec is not supported. The interface guide cited is for release 26.3.R1. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/sas/26-9/books/dk-interface-config/card-mda-port-command-reference.html) · [KB or guide](https://documentation.nokia.com/sas/26-3/pdf/7210_SAS-D_Dxp_K2F1C2T_K2F6C4T_K3SFP+8C_Interface_Configuration_Guide_R26.3.R1.pdf)
- **7210 SAS MACsec (7210 SAS-D; 7210 SAS-K 2F1C2T; 7210 SAS-Dxp models other than 24p)**: Guide note: 'MACsec is supported only on the 7210 SAS-K 2F6C4T ETR, 7210 SAS-K 3SFP+ 8C, and 7210 SAS-Dxp 24p.' Classical-MACsec limit, not a PQC statement. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/sas/26-3/pdf/7210_SAS-D_Dxp_K2F1C2T_K2F6C4T_K3SFP+8C_Interface_Configuration_Guide_R26.3.R1.pdf) · [KB or guide](https://documentation.nokia.com/sas/26-9/books/dk-interface-config/card-mda-port-command-reference.html)
- **Nokia NSP (Network Services Platform 25.8 (latest hardening guide found))**: NSP 25.8 Security Hardening Guide (Aug 2025) has no quantum, ML-KEM or post-quantum text. NSP release notes are behind a sign-in, so this row does not cover releases after 25.8. Key exchange: not post-quantum ready. [Source, vendor docs](https://documentation.nokia.com/nsp/25-8/NSP_Security_Hardening_Guide/NSP_Security_Hardening_Guide_Issue_1.pdf)
- **Nokia Event-Driven Automation (EDA) (EDA 26.4 documentation set)**: The EDA 26.4 documentation does not mention quantum, post-quantum, PQC, ML-KEM or mlkem. Entry page: https://documentation.nokia.com/eda/. [Source, vendor docs](https://docs.eda.dev/26.4/)
- **SR OS / SR Linux release notes (all SR OS and SR Linux releases)**: Release notes are behind Nokia Doc Center login (RN Navigator and the documentation.nokia.com release-notes links redirect to a Nokia login page). First-release dates for SR OS 26.7 PQ SSH/TLS therefore rest on guide text, not release notes. [Source, free account login](https://documentation.nokia.com/rn-navigator/products/)
