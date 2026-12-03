# Cato Networks

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/cato-networks.csv](../data/vendors/cato-networks.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Cato SASE Cloud

- **VPN client**. Models: Cato Client for Windows. From 6.0. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Upgrade the Windows Cato Client to v6.0 or later and ask Cato (feature-releases@catonetworks.com) to enable PQC for your account.
  Vendor's wording: Post-quantum key exchange for Client-to-PoP tunnel handshake; specific algorithm not named
  Notes: Doc published 2026-06-22: 'PQC for Clients is supported on Windows Client v6.0 and higher'; enabled for the entire account; docs say contact feature-releases@catonetworks.com to enable; warns of possible performance impact. Default state not stated. Cato's FIPS article (updated 2026-06-22) states Cato Networks is not FIPS 140-2 or 140-3 certified. Performance: Cato's Client PQC page says 'you may experience significant performance degradation for remote users' because PQC needs larger keys and more computation; it states no hardware or CPU requirement and no published throughput or latency figure was found on Cato's docs or blog. Key exchange: page says 'post-quantum key exchange mechanism' but names no algorithm (no ML-KEM or hybrid wording), so ML-KEM use is unconfirmed.
  [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-is-pqc-for-the-cato-client) · [Announcement](https://knowledge.catonetworks.com/docs/product-updates-march-2-2026)
- **IPsec / IKEv2**. Models: IPsec site tunnels (third-party peers to Cato PoPs). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: turn on a setting.
  What to do: Ask Cato (feature-releases@catonetworks.com) to enable PQC on your IPsec sites and confirm that your peer device supports a PQC/hybrid IKEv2 exchange.
  Vendor's wording: PQC-capable IKEv2 negotiation, hybrid-first (classical plus PQC negotiated together); specific algorithms not named
  Notes: Doc published 2026-10-25: 'PQC for IPsec tunnels is implemented using a hybrid-first IKEv2 negotiation approach' with controlled fallback for peers without PQC; settings in Cato Management Application and API/AccountSnapshot; contact feature-releases@catonetworks.com to enable. Peer-device minimum versions not stated. Cato's FIPS article (updated 2026-06-22) states Cato Networks is not FIPS 140-2 or 140-3 certified. Key exchange: 'hybrid-first IKEv2' is not defined; the page does not say whether the hybrid is an ML-KEM additional key exchange or a post-quantum pre-shared key (RFC 8784), so key exchange is unconfirmed. Implementation (hardware vs software) and performance impact are not stated; no published performance figure found on Cato's docs or blog.
  [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-is-pqc-for-ipsec-tunnels) · [Announcement](https://knowledge.catonetworks.com/docs/product-updates-march-2-2026)
- **TLS**. Models: TLS Inspection (Standard and Advanced PQC levels). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: turn on a setting.
  What to do: Turn on PQC in the Client and Server options of each TLS Inspection rule (TLS 1.3, Inspect action) and confirm availability with Cato for your account.
  Vendor's wording: Standard: PQC and Hybrid-PQC key exchange; Advanced: PQC-only key exchange; requires TLS 1.3 and an Inspect rule; specific algorithms not named
  Notes: Doc published 2026-10-25: 'By default, PQC is disabled'; set per rule and separately for client and server sides under Security \> TLS Inspection; docs also say contact feature-releases@catonetworks.com. Cato's FIPS article (updated 2026-06-22) states Cato Networks is not FIPS 140-2 or 140-3 certified. Key exchange: page says 'PQC and Hybrid-PQC key exchange algorithms' (Standard) and 'PQC-only key exchange' (Advanced) but names no algorithm; does not say whether both client-side and server-side legs negotiate it. Implementation (hardware vs software) and performance impact are not stated; no published performance figure found on Cato's docs or blog.
  [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-is-pqc-for-tls-inspection) · [Announcement](https://knowledge.catonetworks.com/docs/product-updates-march-2-2026)

## Can't be upgraded

- **Cato Socket (X1500A; A version (shown without a letter suffix in the Sockets & Accessories page))**: Nothing public says this will get IPsec / IKEv2; the sources point to newer hardware. Plan to take Cato's free replacement Socket for the X1500A at your subscription renewal (Cato names no replacement model; ask Cato which one) and ask Cato whether the X1500A will get PQC before its July 1, 2030 end of support. [Source, vendor docs](https://knowledge.catonetworks.com/docs/product-lifecycle-notice-end-of-support-for-cato-socket-hardware) · [KB or guide](https://knowledge.catonetworks.com/docs/refreshing-cato-socket-hardware)
- **Cato Socket (X1700A; A version (shown without a letter suffix in the Sockets & Accessories page))**: Nothing public says this will get IPsec / IKEv2; the sources point to newer hardware. Plan to take Cato's free replacement X1700C for your X1700A at your subscription renewal (existing Socket must run Socket version 26.0 or higher) and ask Cato whether the X1700A will get PQC before July 1, 2030. [Source, vendor docs](https://knowledge.catonetworks.com/docs/product-lifecycle-notice-end-of-support-for-cato-socket-hardware) · [KB or guide](https://knowledge.catonetworks.com/docs/refreshing-cato-socket-hardware)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Cato SASE Cloud

- **Crypto inventory**. Models: TLS Inspection PQC logging and monitoring. How to get it: turn on a setting.
  What to do: Use TLS Inspection PQC logs to see which connections already negotiate PQC or hybrid key exchange.
  **Claim check:** Cato's blog (https://www.catonetworks.com/blog/the-post-quantum-journey-begins) names this 'Quantum-Safe TLS Inspection (TLSi)' but describes it as providing 'visibility into the cryptographic posture of TLS connections', so it is monitoring, not a quantum-safe key exchange by the product.
  Vendor's wording: Logs PQC-related TLS parameters for client and server connections, including key exchange and digital signature algorithms
  Notes: March 2, 2026 product update: 'Log PQC-related TLS parameters for client and server connections' and 'Monitor PQC adoption across your environment'. Gives visibility into which connections use PQC, hybrid or classical. Visibility only: logs and enforces policy on PQC parameters negotiated in TLS; this row performs no key exchange itself. Implementation (hardware vs software) and performance impact are not stated; no published performance figure found on Cato's docs or blog.
  [Source, vendor docs](https://knowledge.catonetworks.com/docs/product-updates-march-2-2026) · [KB or guide](https://knowledge.catonetworks.com/docs/what-is-pqc-for-tls-inspection)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Cato SASE Cloud (Cato Client for macOS, iOS, Android, Linux)**: Cato's Client PQC page names Windows only; no PQC statement found for other Client platforms. Cato's Supported Client Versions page lists macOS (to v6.6), Linux (to v6.0), iOS (to v5.9.3) and Android (to v5.7) and does not mention PQC; each Client version reaches end of support one year after release. [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-is-pqc-for-the-cato-client) · [KB or guide](https://knowledge.catonetworks.com/docs/supported-cato-client-versions)
- **Cato Socket (X1500 (all hardware versions, including X1500B))**: Sockets connect to the Cato Cloud over DTLS-based tunnels per Cato docs; no PQC statement found for Socket-to-PoP tunnels. The Socket overview page lists models only and has no PQC or FIPS mention. No Socket firmware/version tied to PQC found. The EOS notice covers only the X1500A (see separate row); it does not say whether X1500B or newer versions are affected. [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-are-cato-sockets)
- **Cato Socket (X1600 series (X1600, X1600 LTE, X1600 5G, X1600 with Wi-Fi 6))**: Models per Socket overview page and March 2, 2026 product update (X1600 5G and Wi-Fi 6 option). No PQC statement found for Socket-to-PoP tunnels. [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-are-cato-sockets)
- **Cato Socket (X1700 series (X1700, X1700C))**: X1700C added in the March 2, 2026 product update (same update that introduced PQC for Client, IPsec, TLS inspection); that update names no Socket PQC feature or Socket version. [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-are-cato-sockets)
- **Cato Socket (vSocket (Azure, AWS, GCP, VMware ESXi))**: Virtual Socket platforms per Socket overview page; no PQC statement found. [Source, vendor docs](https://knowledge.catonetworks.com/docs/what-are-cato-sockets)
- **Cato Socket (X1500, X1600 series, X1700 series, vSocket)**: No public statement found on PQC firmware signing or secure boot for Sockets.
- **Cato SASE Cloud (Cato Management Application (CMA))**: No public statement found on PQC for CMA web or API access; CMA only appears as the place to configure IPsec PQC settings.
- **Cato SASE Cloud (FIPS validation (all Cato components))**: Article dated 2026-06-22: 'Cato Networks is not FIPS-compliant' and 'not FIPS 140-2 or 140-3 certified'; no mention of post-quantum. No Cato entry confirmed on NIST CMVP (search not exhaustive). [Source, vendor docs](https://knowledge.catonetworks.com/docs/fips-compliance-and-tls-configuration-at-cato-networks)
