# Trend Micro

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Endpoint security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/trend-micro.csv](../data/vendors/trend-micro.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### TrendAI Vision One Endpoint Security - Server & Workload Security

- **TLS**. Models: Server & Workload Protection agent and manager. Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Use Vision One Endpoint Security - Server & Workload Security for TLS 1.3 now (listed 'Supported'); PQC is only 'Preparing', so ask TrendAI support for a release and algorithm target.
  **Claim check:** 'PQC Readiness: Preparing' is a status, not support. Title says 'Quantum-Safe Cryptography Readiness' and keywords list ML-KEM, ML-DSA, FIPS 203 and FIPS 204, but the table tracks TLS 1.3 only and states no PQC algorithm or shipped feature.
  Notes: Article KA-0022694 (last updated 2026/03/11) lists TLS 1.3 Support 'Supported' and PQC Readiness 'Preparing'. No date, algorithms or version stated. Ask: target release and groups (ML-KEM hybrid?). HEAD request returns 404; GET returns 200.
  [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0022694)

### TrendAI Deep Security Manager

- **TLS**. Models: Deep Security Manager. From Deep Security 20.0. Announced. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Run Deep Security Manager (Deep Security 20.0) for TLS 1.3, which is listed 'Supported'; PQC is only 'Preparing', so ask TrendAI support for a release and algorithm target.
  **Claim check:** 'PQC Readiness: Preparing' is a status, not support. Title says 'Quantum-Safe Cryptography Readiness' and keywords list ML-KEM, ML-DSA, FIPS 203 and FIPS 204, but the table tracks TLS 1.3 only and states no PQC algorithm or shipped feature.
  Notes: Article lists TLS 1.3 Support 'Supported' and PQC Readiness 'Preparing' (product/version tag: Deep Security 20.0). No date or algorithms stated. HEAD request returns 404; GET returns 200.
  [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0022694)

## Can't be upgraded

- **TrendAI TippingPoint Security Management System (SMS) (TippingPoint SMS H3 XL HW; H3 XL; TPNN0303; TPNN0046; C1J60A)**: Nothing public says this will get Management plane; the sources point to newer hardware. Replace TippingPoint SMS H3 XL HW (TPNN0303) with TippingPoint SMS H4 XL HW (TPNN0335), the replacement named in the vendor bulletin; end of support was June 30, 2025. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0017097)
- **TrendAI TippingPoint TPS T-Series (TippingPoint 440T HW; TippingPoint 2200T HW; T-Series; TPNN0291; TPNN0292)**: Nothing public says this will get Other; the sources point to newer hardware. Replace TippingPoint 440T HW (TPNN0291) or 2200T HW (TPNN0292); the 2020 bulletin names 1100TX (TPNN0321) and 5500TX (TPNN0322), but those are end of sale, so ask about the 5600TXE. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0017097)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### TrendAI Vision One Network Security (TippingPoint)

- **Crypto inventory**. Models: TippingPoint TPS devices reporting to Vision One Network Overview. How to get it: not stated.
  What to do: If TippingPoint devices report to Vision One, open Network Security, then Network Overview, and use the Encrypted Traffic Summary widget to see how much traffic already uses PQC.
  Notes: Visibility only: Encrypted Traffic Summary widget shows TLS versions and PQC usage in traffic seen by TippingPoint devices. Does not say the TPS itself uses PQC. Page does not list PQC groups detected or required TOS version. Page needs a cookie on first request (one 301 then 200).
  [Source, vendor docs](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-network-encrypted-traffic-pqc)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **TrendAI Vision One Endpoint Security - Standard Endpoint Protection (Standard Endpoint Protection)**: Article lists TLS 1.3 Support 'Planned' and PQC Readiness 'Pending TLS 1.3'. TLS 1.3 is itself a gap. No dates. Article says products must support TLS 1.3 before adopting PQC. HEAD request returns 404; GET returns 200. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0022694)
- **TrendAI Apex One (On-Premise) (Apex One)**: Article lists TLS 1.3 Support 'Planned' and PQC Readiness 'Pending TLS 1.3'. Article: timelines for TLS 1.3 on Apex One and Apex Central on-premise have not been announced. HEAD request returns 404; GET returns 200. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0022694)
- **TrendAI Apex Central (On-Premise) (Apex Central)**: Article lists TLS 1.3 Support 'Planned' and PQC Readiness 'Pending TLS 1.3'. No timeline announced; article says to contact TrendAI technical support. HEAD request returns 404; GET returns 200. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0022694)
- **TrendAI TippingPoint TPS (own TLS/IPsec/management) (1100TX, 5500TX, 8200TX, 8400TX, 5600TXE, 8600TXE, 9200TXE, vTPS)**: TPS 6.6.0 release notes (5 pages) have no mention of quantum, Kyber, ML-KEM or TLS 1.3. TippingPoint product page also has no PQC text. Ask about TLS 1.3 inspection and PQC on TPS. Lifecycle: 8200TX and 8400TX end of life June 30, 2030 (KA-0018989); 1100TX and 5500TX end of life Dec 31, 2030 (KA-0020928). Both notices recommend TXE series. Hardware context: TPS 6.0.0 notes say TXE devices offer 'improved hardware acceleration' (threat inspection, not PQC); TPS 6.1.0 notes give 9200TXE classical TLS inspection of 40 Gbps and 20,000 TLS connections per second (https://docs.trendmicro.com/all/tip/tps/v6.1.0/en-us/TPS\_6\_1\_Release\_Notes.pdf). No PQC performance figure published. [Source, third party](https://ohc.blob.core.windows.net/o-help/manual/40901e9d-4a6f-4bc1-a4cb-e8979d160c0c/TPS_6_6_Release_Notes.pdf) · [KB or guide](https://success.trendmicro.com/en-US/solution/KA-0018989)
- **TrendAI TippingPoint Security Management System (SMS) (SMS)**: CMVP cert 5131 'Trend Micro Java Crypto Module' (FIPS 140-3, Active, sunset 7/28/2029) covers SMS. No ML-KEM or ML-DSA found on the certificate page. Separate cert 5357 'TippingPoint FIPS Cryptographic Module' (FIPS 140-3, Active, sunset 8/26/2029) lists no PQC algorithms either. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5131)
- **TrendAI Deep Discovery Inspector (Deep Discovery Inspector 6.8)**: Adjacent fact only. Hotfix 1123: inline DDI 'cannot inspect TLS connections when those connections use TLS 1.3 with hybridized Kyber support' (browser-initiated, Chrome/Edge 124). Hotfix fixes inspection. No statement DDI uses PQC itself. Readme updated March 17, 2026. [Source, vendor docs](https://files.trendmicro.com/documentation/readme/ddi/6.8/ddi_6.80_lx_en_criticalpatch1139_b1139_EN_critical_patch_Readme.html)
- **TrendAI Vision One platform (console, API, cloud endpoints) (Vision One)**: Platform product page and web searches for post-quantum, ML-KEM and quantum-safe found no TrendAI statement on console or API TLS key exchange, data at rest or signing. Ask TrendAI for a trust center statement. [Source, vendor docs](https://trendmicro.com/en/business/products/one-platform.html)
- **TrendAI Vision One Network Security (cloud) / Cloud One Network Security (Cloud One Network Security)**: TLS inspection page found (fetched body was table of contents only) with no PQC or TLS 1.3 statement. Not listed in KA-0022694. Searches found nothing on PQC. [Source, vendor docs](https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-network-security-TLS-inspection)
- **TrendAI Email Security (Email Security (cloud))**: TLS 1.3 is supported: 'supports the following TLS protocols in descending order of priority: TLS 1.3, TLS 1.2, TLS 1.1 and TLS 1.0'. No PQC key exchange statement found. Per-peer minimum TLS versions, DANE and MTA-STS exist. Supported-products list (KA-0004690) shows TrendAI Email Security with End-of-Sale 31-Dec-25 and End-of-Life 31-Dec-27. [Source, vendor docs](https://docs.trendmicro.com/en-us/documentation/article/trend-micro-email-security-online-help-about-tls-peers)
- **TrendAI Deep Security Agent (Intrusion Prevention TLS inspection) (Deep Security 20 LTS agent, Advanced TLS Traffic Inspection)**: Page says Advanced TLS Traffic Inspection covers all TLS 1.3 traffic (PFS ciphers). No mention of hybrid PQC groups or whether traffic with them is inspected. [Source, vendor docs](https://help.deepsecurity.trendmicro.com/aws/intrusion-prevention-ssl-traffic.html)
- **TrendAI Deep Security (Deep Security 9.0, 9.5, 9.6, 10.0, 11.0 and 12.0 LTS)**: LTS lifecycle table: Deep Security 12.0 end of extended support (EOL) 20-Jun-2023; the table says 'These versions have reached EOL' for older rows. Vendor makes no PQC statement for these versions. [Source, vendor docs](https://help.deepsecurity.trendmicro.com/dates-lts.html)
- **TrendAI Deep Security (Deep Security 20 (GA and all updates released in 2020 or 2021))**: LTS lifecycle table: end of extended support (EOL) 31-Dec-2024 for 2020 updates and 31-Dec-2025 for 2021 updates. Updates released in 2022 reach EOL 31-Dec-2026. Deep Security Manager is listed 'Preparing' for PQC in KA-0022694 (tagged Deep Security 20.0). [Source, vendor docs](https://help.deepsecurity.trendmicro.com/dates-lts.html)
- **TrendAI Deep Discovery Inspector (Deep Discovery Inspector 5.6 SP1, 6 and 6.2 (hardware appliance))**: Supported-products page, End-of-Life table: 6.2 EOL 30-Apr-26, 6 EOL 30-Jun-25, 5.6 SP1 EOL 31-Aug-23. Page says older products 'have already reached End-of-Life and are no longer supported by TrendAI'. No PQC statement for any DDI version. [Source, vendor docs](https://success.trendmicro.com/en-US/solution/KA-0004690)
