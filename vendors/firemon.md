# FireMon

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Security tools.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/firemon.csv](../data/vendors/firemon.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Asset Manager (formerly Lumeta)

- **Data at rest**. Models: Asset Manager Command Center and Scouts; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. How to get it: turn on a setting.
  What to do: If you need disk encryption on Asset Manager, follow the documented LUKS /var procedure; it needs console access at each reboot.
  Vendor's wording: AES (LUKS aes-xts-plain64, 512-bit key shown in docs); symmetric only
  Notes: Manual command-line procedure to LUKS-encrypt /var; requires console entry of a passphrase at every boot and carries data-loss risk if the passphrase or header file is lost. Not a post-quantum algorithm; symmetric cipher only. Implemented with cryptsetup/LUKS (software disk encryption, per the page). Implementation not stated by FireMon (software packaging only), recorded unknown. The vendor procedure carries no version limit.
  [Source, vendor docs](https://docs.firemon.com/enterprise/Content/FAM/Support/Data_at_Rest_Encryption.htm)

## Can't be upgraded

- **Security Manager (FMOS platform) (FMOS Feature release 2025.2.x; n/a (software or virtual appliance))**: End of life; will not get Management plane. Upgrade to a current 2026.x FMOS release; 2025.2.x is listed as past end of support and gets no patches. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/Release_Notes/2025_Release_Process.htm)
- **Security Manager (FMOS platform) (FMOS Enterprise release 2025.1.x; n/a (software or virtual appliance))**: End of life; will not get Management plane. Upgrade 2025.1.x to a current 2026.x FMOS release; support for 2025.1.x ends per FireMon's schedule and no PQC is promised on any release yet. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/Release_Notes/2025_Release_Process.htm)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Asset Manager (formerly Lumeta)

- **Crypto inventory**. Models: Asset Manager Command Center and Scouts; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found). From 5.6. How to get it: software update.
  What to do: Upgrade Asset Manager to 5.6 or later (current GA is 5.8) and use the SSL/TLS checker to find devices that offer ML-KEM; upgrade path to 5.6 is from 5.4 or 5.5.
  Vendor's wording: ML-KEM (TLS 1.3 post-quantum key exchange group), detection and reporting only
  Notes: Release note says the SSL/TLS checker tests TLS 1.3 connections using PQC and reports devices that support the ML-KEM group. This scans other devices; it does not say Asset Manager's own TLS uses PQC. Whether the checker is on by default is not stated. Release 5.6 dated 6 February 2026; 5.7 (14 May 2026) and 5.8 (21 Sept 2026) are later GA releases. Key exchange: the checker only tests other devices for ML-KEM support (visibility); the release note says nothing about Asset Manager's own sessions using ML-KEM, so pqc\_key\_exchange is n/a. Wording ('tests TLS 1.3 connections using PQC ... report on devices that support the ML-KEM group') matches that scope. Implementation: delivered as a VM image/software release per the system requirements page. No published performance figure for the checker found in the Asset Manager release notes or the public docs. Implementation not stated by FireMon (software packaging only), recorded unknown.
  [Source, vendor docs](https://docs.firemon.com/enterprise/Content/FAM/ReleaseNotes/FAM_5.6.htm)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Asset Manager (formerly Lumeta) (Asset Manager Command Center and Scouts; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Docs: compliant with FIPS 140-2 when FIPS mode is enabled via CLI; as of FAM 5.0 FIPS mode is on by default. FIPS mode blocks WMI, BGP, some Profiling, the SNMPv3 Walk tool, UI deeplinks and curl from the Bash shell. 5.7 and 5.8 on Azure have a known issue after disabling FIPS. Underlying OS is Rocky 9 for 5.0 and later (docs/FAM/System\_Requirements\_\_\_Specifications.htm); 5.7 moved Rocky 9.5 to 9.6. No PQC for the management web UI or SSH is documented. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/FAM/FIPS.htm)
- **Security Manager (FMOS platform) (Security Manager, Policy Planner, Policy Optimizer, Risk Analyzer, Insights (FMOS); n/a (software or virtual appliance; no FireMon-branded hardware part numbers found); FMOS runs on physical machine, VMware, KVM, AWS, Azure, GCP and OCI)**: FMOS exposes a System Crypto Policy with DEFAULT, LEGACY, FUTURE and STRICT-TLS options described as Red Hat Enterprise Linux 8 policy levels; no PQC option is listed. Distributor and marketplace pages also call the product Policy Manager; not confirmed as a separate product. FMOS follows Rocky Linux 8 for drivers (docs/FMOS/About\_FMOS/Supported\_Formats.htm). Reviewed against Enterprise 2026.1.10 documentation. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/FMOS/FMOS_ADMIN_TOOL/OS/System_Crypto_Policy.htm)
- **Security Manager (FMOS platform) (Security Manager Data Collector (syslog-over-TLS); n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Change log, release 2026.2.8 (Oct 28, 2026): Data Collector now accepts TLS 1.2 in addition to TLS 1.3 to support Check Point devices; no configuration needed. Shows TLS 1.3 is supported but no ML-KEM or other PQC group is mentioned. [Source, vendor docs](https://docs.firemon.com/feature/Content/Release_Notes/2026_Release_Change_Log.htm) · [KB or guide](https://docs.firemon.com/enterprise/Content/FMOS/FMOS_ADMIN_TOOL/SecMgr/Enable_Syslog_over_TLS.htm)
- **Security Manager (FMOS platform) (Security Manager backend (Java services); n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Change log, release 2026.2.4 (June 26, 2026): upgrade to Spring Boot 4 enables Java 25 support. FireMon does not say that this brings PQC to Security Manager TLS. [Source, vendor docs](https://docs.firemon.com/feature/Content/Release_Notes/2026_Release_Change_Log.htm)
- **Security Manager (FMOS platform) (Security Manager firewall policy and VPN visibility; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Product page and 2026 release change log (2026.2.0 to 2026.2.9) contain no quantum, PQC, ML-KEM or IPsec-algorithm reporting. Searches of FireMon's published enterprise docs (about 1,300 pages) found PQC only in the Asset Manager 5.6 release note. [Source, vendor docs](https://www.firemon.com/products/)
- **Security Manager (FMOS platform) (Security Manager (FMOS) User Center KB and downloads; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: FireMon's own site labels Knowledge Base and downloads as login required. A support article on FMOS weak ciphers and the FUTURE crypto policy (supportcenter.firemon.com) redirects to a login; content not read. [Source, customer support portal](https://usercenter.firemon.com/Users/Login?ReturnUrl=%2F)
- **Policy Planner (add-on to Security Manager) (Policy Planner; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Listed on the FireMon products page as a Security Manager add-on (automates firewall change workflows); no PQC statement found. Inherits the FMOS platform crypto settings above. [Source, vendor docs](https://www.firemon.com/products/)
- **Policy Optimizer (add-on to Security Manager) (Policy Optimizer; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Listed on the FireMon products page (automates rule optimization); no PQC statement found. [Source, vendor docs](https://www.firemon.com/products/)
- **Risk Analyzer (add-on to Security Manager) (Risk Analyzer; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Listed on the FireMon products page (simulates risk before changes); no PQC statement found. [Source, vendor docs](https://www.firemon.com/products/)
- **Insights (Insights; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found))**: Listed on the FireMon products page (AI-driven dashboards and reporting); no PQC statement found. FireMon Agentic AI features announced on the site do not mention PQC. [Source, vendor docs](https://www.firemon.com/products/)
- **Cloud Defense (Cloud Defense (SaaS); n/a (SaaS))**: Product page describes cloud compliance, inventory, misconfiguration and threat detection; no quantum or PQC statement found. SaaS, so TLS settings are vendor-managed. [Source, vendor docs](https://www.firemon.com/products/cloud-defense)
- **Asset Manager (formerly Lumeta) (Asset Manager 4.x and earlier (CentOS 7 guest OS); n/a (software or virtual appliance))**: Vendor: 5.0 changes the OS from CentOS 7 to Rocky Linux 9 and typical upgrades are not supported; 5.0 needs a backup, install of 5.0 (new VM or same VM), a new license and a restore. Upgrade to 5.6 is supported only from 5.4 or 5.5. Release notes older than 5.4 are available only by contacting docs@firemon.com. Vendor does not state a PQC exclusion for these versions. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/FAM/Upgrading_to_5.0.htm)
- **Security Manager (FMOS platform) (FMOS systems built with a 4 GB /boot partition; n/a (software or virtual appliance))**: FMOS Update Advisory: 4 GB /boot partitions are no longer supported effective January 2026 and cannot be expanded; upgrade fails. This is an upgrade blocker for any future release, not a PQC statement. [Source, vendor docs](https://docs.firemon.com/enterprise/Content/Release_Notes/FMOS_Advisory.htm)
