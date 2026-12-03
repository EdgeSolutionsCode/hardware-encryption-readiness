# Sophos

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security, Endpoint security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/sophos.csv](../data/vendors/sophos.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Sophos Firewall (SFOS)

- **TLS · hybrid-ML-KEM**. Models: XGS Series hardware; XGS (XG and SG hardware not supported on SFOS 22.0 GA and later). From SFOS 22.0 MR2 (Build 546). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: software update.
  What to do: Upgrade to SFOS 22.0 MR2 or later, then enable the PQC IPS patterns and set Allow, Drop or Reset in a custom IPS rule.
  Vendor's wording: Detects and blocks pure and hybrid ML-KEM key exchange in IPS (pattern names not confirmed from Sophos docs)
  Notes: Detection and control only; the firewall does not itself negotiate PQC. 'New IPS patterns for PQC have been introduced with the default action set to Disabled'; admins create custom IPS rules (Allow, Drop, Reset). Release notes state XGS 2380, 3380, 4580 and 5580 support SFOS 22.0 MR2 and later. Per-model list for other XGS models not given on this page. \| PQC key exchange: Detect/block only: the firewall does not establish session keys with ML-KEM here; it inspects other parties' PQC key exchange. Hardware/software: Sophos does not say whether PQC detection runs on the Xstream Flow processor or the CPU. No published performance figure for PQC IPS found (searched Sophos site, docs and community, December 2026).
  [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_220_rn.html) · [Announcement](https://www.sophos.com/en-us/blog/sophos-firewall-v22-mr2)
- **TLS · hybrid-ML-KEM**. Models: Virtual, software and cloud appliances. From SFOS 22.0 MR2 (Build 546). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: software update.
  What to do: Upgrade the virtual or cloud firewall to SFOS 22.0 MR2 or later, then enable the PQC IPS patterns you want.
  Vendor's wording: Detects and blocks pure and hybrid ML-KEM key exchange in IPS
  Notes: Release notes list virtual, software and cloud platforms as supported form factors for SFOS 22.0; PQC feature is stated for the firewall generally, not per platform. Detection and control only. PQC IPS patterns default to Disabled. \| PQC key exchange: Detect/block only: no session keys are established with ML-KEM by the firewall here. No published performance figure for PQC IPS found (searched December 2026); implementation (CPU or offload) not stated.
  [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_220_rn.html) · [Announcement](https://www.sophos.com/en-us/blog/sophos-firewall-v22-mr2)
- **TLS**. Models: XGS Series hardware; virtual, software and cloud appliances. From SFOS 22.0 MR2 (Build 546). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. How to get it: software update.
  What to do: Upgrade to SFOS 22.0 MR2 or later; ask Sophos whether Web Protection behavior needs configuration for your TLS inspection setup.
  Vendor's wording: Web Protection blocks web sessions that negotiate PQC algorithms the firewall does not support
  Notes: Quote: 'Web Protection prevents web sessions from negotiating unsupported PQC algorithms.' Default state of this behavior is not stated in the release notes. Same-day community post confirms wording: https://community.sophos.com/sophos-xg-firewall/b/blog/posts/sophos-firewall-v22-mr2-now-available \| PQC key exchange: Web Protection blocks sessions that negotiate PQC algorithms the firewall does not support, so the firewall's own TLS proxying is not shown to use ML-KEM. No published performance figure for PQC web sessions found (searched December 2026).
  [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_220_rn.html) · [Announcement](https://www.sophos.com/en-us/blog/sophos-firewall-v22-mr2)
- **TLS · ML-KEM, Kyber**. Models: Virtual, software, cloud and XGS Series. From SFOS 21.5 GA (Build 171). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: software update.
  What to do: If sites fail to load through DPI because browsers send ML-KEM key shares, upgrade to SFOS 21.5 or later (22.0 MR2 or later preferred).
  Vendor's wording: ML-KEM (Kyber) key exchange from browsers; compatibility fix only
  Notes: Not PQC support. 21.5 GA 'Path MTU discovery in DPI mode' resolves connection errors caused by browser ML-KEM (Kyber) key exchange. Relevant if a customer sees sites failing through DPI on older SFOS. A Sophos KBA (KBA-000009276) on the same topic could not be opened. \| PQC key exchange: Compatibility fix for passing browser ML-KEM traffic; the firewall performs no ML-KEM key exchange.
  [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_215_rn.html)

## Planned or in preview

### Sophos Firewall (SFOS)

- **TLS**. Models: XGS Series hardware; virtual, software and cloud appliances. From not yet released. Announced (In progress as of 2026-12-01; no target date). Default not stated. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: No PQC TLS on the firewall today; watch Sophos release notes for SFOS 23.0 maintenance releases and ask Sophos before planning.
  Vendor's wording: Hybrid post-quantum TLS via OpenSSL 3.5+ (on the firewall itself)
  Notes: Trust page 'Last updated: December 01, 2026' lists status 'In progress' with no target date for this item; company-wide commitment is 'quantum readiness across our products and services by 2029'. SFOS 23.0 GA (Build 371, November 4, 2026) release notes show no PQC, ML-KEM or OpenSSL-version mention. Page: 'Post-quantum cryptographic modules are still going through FIPS validation.' \| PQC key exchange: Not shipped: Sophos lists hybrid PQC TLS as 'In progress'; SFOS 22.0 and 23.0 release notes show no ML-KEM key exchange by the firewall. No PQC throughput or CPS figure published. Related classical figure only: new XGS 2380, 3380, 4580, 5580 'up to 16 Gbps TLS inspection throughput' (https://www.sophos.com/en-us/press/press-releases/2026/11/sophos-helps-organizations-secure-the-ai-era-network), not PQC.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)
- **IPsec / IKEv2 · ML-KEM**. Models: XGS Series hardware; virtual, software and cloud appliances. From not yet released. Announced (In progress as of 2026-12-01; no target date). Default not stated. Waiting on FIPS validation. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: IPsec VPNs on Sophos Firewall are not quantum-safe today; use pre-shared-key-strength planning and ask Sophos for the SFOS version that will carry ML-KEM.
  Vendor's wording: ML-KEM for IPsec VPN (parameter set and IKEv2 mechanism not stated)
  Notes: Trust page 'Last updated: December 01, 2026' lists status 'In progress' with no target date for this item; company-wide commitment is 'quantum readiness across our products and services by 2029'. Current docs found list only classic DH groups for IKEv2 (v20 docs: groups 27-30 and curve25519 group 31). No ML-KEM or RFC 9370 mention in SFOS 22.0 or 23.0 release notes. \| PQC key exchange: Not shipped: Sophos lists ML-KEM for IPsec as 'In progress'; SFOS 22.0 and 23.0 release notes show no ML-KEM in IPsec. Hardware/software for ML-KEM not stated. Related, not PQC: Sophos says the XGS Xstream Flow processor offloads IPsec ESP encapsulation/decapsulation using its 'hardware crypto capabilities' with a preliminary 'up to 5X' VPN capacity gain, final numbers not found (https://www.sophos.com/en-us/blog/xstream-fastpath-in-sfos-v19); the page says nothing about ML-KEM or IKE key exchange. No published performance figure for PQC IPsec.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)
- **Firmware signing**. Models: XGS Series hardware. Announced (Target: 2029 (company-wide)). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: Ask Sophos which XGS models can receive PQC-signed firmware; the trust page says some changes may require replacing older hardware or updating configuration.
  Vendor's wording: Signed firmware/software moving to NIST-standardized PQC or hybrid (no algorithm named)
  Notes: Page lists signed firmware and software among priorities after data in transit and authentication; no product row, version or model is given. No secure-boot or root-of-trust PQC statement found.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos Connect (VPN client)

- **VPN client · ML-KEM**. Models: Sophos Connect client. From not yet released. Announced (In progress as of 2026-12-01; no target date). Default not stated. Waiting on FIPS validation. Hybrid not stated. Key exchange: not post-quantum ready. How to get it: not stated.
  What to do: Sophos Connect has no stated PQC support yet; keep it current and ask Sophos when a PQC-capable client ships.
  Vendor's wording: Client updates to match firewall ML-KEM for IPsec (details not stated)
  Notes: Trust page 'Last updated: December 01, 2026' lists status 'In progress' with no target date for this item; company-wide commitment is 'quantum readiness across our products and services by 2029'. Latest Connect release notes read: Sophos Connect 2.5 MR2 (November 23, 2026) updates OpenSSL to 3.5.9 and fixes OpenVPN and strongSwan CVEs; notes do not mention PQC or ML-KEM (https://docs.sophos.com/releasenotes/output/en-us/nsg/connect\_rn.html). \| PQC key exchange: Not shipped: Sophos lists Sophos Connect client updates as 'In progress'; Connect 2.5 MR2 notes show no PQC.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos) · [KB or guide](https://docs.sophos.com/releasenotes/output/en-us/nsg/connect_rn.html)

### Sophos Endpoint / Intercept X

- **TLS**. Models: Sophos Endpoint for Windows, macOS, Linux. From not yet released. Announced (Planned; no date (2029 company-wide target)). Default not stated. Waiting on FIPS validation. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Endpoint PQC depends on OS vendor support (Windows, macOS); keep OS and Sophos Endpoint current and ask Sophos for dates.
  Vendor's wording: Adopt OS post-quantum suites from Microsoft and Apple; hybrid fallback for older OS versions
  Notes: Status 'Planned' on trust page (updated 2026-12-01). Page also says Sophos Firewall and Sophos Endpoint will detect and control PQC connections first, then fully inspect them. No Endpoint PQC release notes found.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos Central / Sophos Fusion and cloud services

- **Management plane**. Models: Sophos Central, Fusion platform. Announced (In progress as of 2026-12-01; no target date). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: not stated.
  What to do: No action; cloud-side change. Ask Sophos for the date your tenant's console and agent traffic use hybrid key exchange.
  Vendor's wording: Hybrid post-quantum key exchange as cloud providers make it available
  Notes: Status 'In progress'. Provider-dependent, so timing is outside Sophos control. Fusion naming: Sophos Central now appears under Sophos Fusion on Sophos pages.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos ZTNA (transitioning to Sophos Workspace Protection)

- **SSH**. Models: Sophos ZTNA gateway and agent. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No PQC available for ZTNA today; ask Sophos whether Workspace Protection will carry the planned changes.
  Vendor's wording: Post-quantum SSH key exchange (OpenSSH 10+)
  Notes: Status 'Planned' for 'Network infrastructure (switches, access points, ZTNA, NDR)'. Standalone ZTNA is folded into Sophos Workspace Protection; standalone term SKUs ended May 1, 2026 (https://www.sophos.com/en-us/partner-news/sophos-ztna-transition-to-sophos-workspace-protection), which does not mention PQC.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos NDR

- **SSH**. Models: Sophos NDR sensors and NDR Essentials. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No PQC available for NDR today; ask Sophos for a date for SSH key exchange on NDR sensors.
  Vendor's wording: Post-quantum SSH key exchange (OpenSSH 10+)
  Notes: Status 'Planned' under 'Network infrastructure (switches, access points, ZTNA, NDR)'. SFOS 22.0 MR1 notes say NDR Essentials supports all Sophos Firewall platforms; no NDR PQC detection claim found.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos Switch

- **SSH**. Models: Sophos Switch series. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No PQC on Sophos Switch today; ask Sophos which switch models will get the update.
  Vendor's wording: Post-quantum SSH key exchange (OpenSSH 10+)
  Notes: Status 'Planned' under 'Network infrastructure (switches, access points, ZTNA, NDR)'. Trust page notes some changes may need replacement of older hardware; no model list.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos Access Points

- **SSH**. Models: Sophos APX / AP series. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No PQC on Sophos access points today; ask Sophos which models will get the update.
  Vendor's wording: Post-quantum SSH key exchange (OpenSSH 10+)
  Notes: Status 'Planned' under 'Network infrastructure (switches, access points, ZTNA, NDR)'. No access point models named on the page.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos Email

- **TLS**. Models: Sophos Email. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No PQC email transport from Sophos today; ask Sophos for timing and check your mail-flow partners' PQC support.
  Vendor's wording: Email transport and S/MIME aligned with post-quantum standards (no algorithm named)
  Notes: Status 'Planned': 'as ecosystem support matures'. No Sophos Email PQC release notes found.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

### Sophos MDR / XDR and managed services

- **Other**. Models: Sophos MDR, Sophos XDR. Announced (Planned; no date). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No customer action expected; ask Sophos when platform transport upgrades apply.
  Vendor's wording: Transport and authentication upgrades through the shared cloud platform
  Notes: Status 'Planned'. Delivered through the shared cloud platform, so no customer-side install is implied.
  [Source, vendor announcement](https://www.sophos.com/en-us/trust/post-quantum-cryptography-at-sophos)

## Can't be upgraded

- **Sophos Firewall (SFOS) (XG Series hardware (for example XG 210); XG Series (pre-XGS))**: Not supported, per the vendor's end-of-support notice. Newer hardware is needed. Replace XG hardware with the equivalent XGS model (Sophos example: XG 210 to XGS 2100), then run SFOS 22.0 MR2 or later. [Source, vendor docs](https://community.sophos.com/sophos-xg-firewall/b/blog/posts/lifecycle-news-sophos-xg-series-hardware-sos-v19-eol) · [KB or guide](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_220_rn.html)
- **Sophos Firewall (SFOS) (SG Series appliances running SFOS; SG Series (UTM-era hardware))**: Not supported, per the vendor's end-of-support notice. Newer hardware is needed. Replace SG hardware with an XGS model (Sophos offers an SG migration promotion; ask your Sophos partner for the matching XGS model) and run SFOS 22.0 MR2 or later. [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/sf_220_rn.html) · [Announcement](https://community.sophos.com/sophos-xg-firewall/b/blog/posts/lifecycle-news-sophos-xg-series-hardware-sos-v19-eol)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Sophos Firewall (SFOS) (XGS Series hardware; virtual, software and cloud appliances)**: Certificate 4925: FIPS 140-3, Level 1, active, validated 12/18/2024, sunset 7/10/2029; algorithm list (CAVP A4481) includes AES, DRBG, ECDSA, EdDSA, RSA, SHA-2/3, HMAC, KDFs, TLS 1.2/1.3 KDFs. Tested platforms and SFOS versions not visible on the certificate page; the 22.0 release notes say 22.0 GA and maintenance releases use FIPS-certified modules. \| PQC key exchange: Validated module lists no ML-KEM, ML-DSA or LMS algorithms. Key exchange: not post-quantum ready. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4925)
- **Sophos Mobile and other lines not named on the trust page (Sophos Mobile)**: Sophos Mobile is not listed on the Sophos PQC trust page and no PQC statement was found. Not specifically searched beyond the trust page and release-note searches.
- **Sophos UTM (Sophos UTM 9.7 (SG Series appliances running UTM); SG Series)**: UTM 9.7 release notes list one item, MR 21 (NUTM-14729, Web): 'Websites didn't load due to Kyber/ML-KEM support.' Latest listed is 9.7 MR 24 (March 11, 2026). No PQC feature and no product-level end-of-life statement found on that page. [Source, vendor docs](https://docs.sophos.com/releasenotes/output/en-us/nsg/utm_97_rn.html)
