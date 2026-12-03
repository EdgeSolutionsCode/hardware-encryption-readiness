# BeyondTrust

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Identity.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/beyondtrust.csv](../data/vendors/beyondtrust.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### Privileged Remote Access (On-premises and Cloud)

- **Other**. Announced (November 6, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: Nothing to enable yet; ask your BeyondTrust account team for PQC roadmap timing and plan to keep classical crypto until a PQC release ships.
  **Claim check:** BeyondTrust's blog names no algorithm, KEM, version or date for its quantum-readiness roadmap statement and describes no shipping feature.
  Vendor's wording: none named
  Notes: Blog (dated November 6, 2026) says 'Post-quantum readiness is on the Privileged Remote Access roadmap', aligned to NIST FIPS 203/204/205; no date, algorithm, KEM, hybrid mode or version given; refers readers to the account team for timing. Blog also states PRA 'is not a cryptographic migration tool'. No performance figure published.
  [Source, vendor announcement](https://www.beyondtrust.com/blog/entry/quantum-readiness-privileged-access-governance)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Privileged Remote Access (On-premises and Cloud)**: PRA Ciphers page lists only classical SSH key exchange; no ML-KEM, sntrup or other hybrid KEM. Docs release-notes index (26.3.1 listed as November 2026) and 78 changelog pages across products had no quantum/ML-KEM mention (a text search of the pages read). FIPS 140-3 statement (docs.beyondtrust.com/pra/docs/fips-140-3-compliance-statement) lists OpenSSL 3.1, AES-128/256, SHA-256/384, no PQC. Current PRA release: 26.3.1. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.beyondtrust.com/pra/docs/ciphers)
- **Privileged Remote Access (On-premises and Cloud)**: On-prem TLS configuration page lets admins reorder enabled/disabled TLS 1.3 and 1.2 cipher suites; names no suites, key-exchange groups or post-quantum/ML-KEM support. [Source, vendor docs](https://docs.beyondtrust.com/pra/docs/on-prem-security-tls-configuration)
- **Remote Support (On-premises and Cloud)**: Remote Support Ciphers page lists only classical SSH key exchange; no ML-KEM or hybrid KEM. Advisory BT26-05 (October 15, 2026) is a vulnerability, not crypto. Public docs scanned showed no PQC statement for Remote Support. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.beyondtrust.com/rs/docs/ciphers)
- **Remote Support (On-premises and Cloud)**: FIPS 140-3 statement lists 'OpenSSL 3.1' for all data encryption and network communications, no CMVP certificate number and no PQC. Product page claims 'the only remote support product with FIPS 140-2, Level 1 Validation' (CMVP #3881, FIPS 140-2, now Historical per NIST). The Remote Support TLS configuration page (docs.beyondtrust.com/rs/docs/on-prem-appliance-tls-configuration) could not be opened, so its contents are not recorded. [Source, vendor docs](https://docs.beyondtrust.com/rs/docs/fips-140-3-compliance-statement)
- **Password Safe (BeyondInsight / Password Safe, incl. U-Series Appliance)**: FIPS page cites FIPS 140-2 third-party modules, no CMVP certificate, and states 'FIPS mode is not supported in BeyondInsight and Password Safe Cloud deployments'. No PQC mention on that page, on beyondtrust.com/products/password-safe, or in 78 changelog pages including the Password Safe release notes (26.1.0.878 listed as a release). [Source, vendor docs](https://docs.beyondtrust.com/bips/docs/bi-fips)
- **Endpoint Privilege Management (Windows, Mac and Cloud)**: Product page has no quantum, PQC, algorithm or FIPS mention; EPM release notes (windows, mac, cloud, Unix/Linux indexes and changelog pages) had no quantum mention. Advisory BT26-04 (August 17, 2026) is a vulnerability, not crypto. [Source, vendor docs](https://www.beyondtrust.com/products/endpoint-privilege-management)
- **Endpoint Privilege Management for Unix & Linux (docs space epm-l)**: FIPS 140-2 statement lists OpenSSL 1.0.2a (old, pre-3.x) and no PQC; no CMVP number. Page title says EPM Linux docs space (epm-l); mapping to exact product edition not independently confirmed. [Source, vendor docs](https://docs.beyondtrust.com/epm-l/docs/fips-140-2-compliance-statement)
- **Entitle**: Product page has no quantum, PQC, algorithm or FIPS mention (only 'hold your keys in your own VPC or Entitle's KMS'). Entitle 2026 release-notes index and changelog pages had no quantum mention. SaaS. [Source, vendor docs](https://www.beyondtrust.com/products/entitle)
- **Identity Security Insights**: Pathfinder page describes it as visibility into identities, access and paths to privilege; no quantum/PQC/cryptography mention. It does not inventory cryptography (blog's 'inventory' means privileged access paths), so it is not a crypto-inventory tool. [Source, vendor docs](https://www.beyondtrust.com/pathfinder)
- **Pathfinder (unified console)**: Pathfinder page lists Identity Security Insights, AI Agent Security, Password Safe, PRA, Entitle, EPM, Remote Support, AD Bridge, Workload Credentials; no quantum/PQC/cryptography mention. SaaS console; TLS posture not documented there. [Source, vendor docs](https://www.beyondtrust.com/pathfinder)
- **Active Directory (AD) Bridge**: Pathfinder page lists AD Bridge as extending AD authentication to Unix/Linux; no PQC mention found on that page or in release-note pages checked. [Source, vendor docs](https://www.beyondtrust.com/pathfinder)
- **Workload Credentials / AI Agent Security**: Pathfinder page lists both; no quantum/PQC mention. [Source, vendor docs](https://www.beyondtrust.com/pathfinder)
