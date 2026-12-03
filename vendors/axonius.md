# Axonius

**Detection tooling only.** Sells tooling that finds classical cryptography, but no PQC was found in the products themselves.

Category: Security tools.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/axonius.csv](../data/vendors/axonius.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Axonius Asset Cloud (Cyber Asset Management)

- **Crypto inventory**. Models: Cryptographic exposure use case (PQC Exposure Management). How to get it: turn on a setting.
  What to do: Use the PQC Exposure queries to find quantum-vulnerable certificates and VPN/TLS settings in your estate; ask your Axonius SE or TAM for the current dashboards.
  Vendor's wording: Detects RSA/ECC/DH/DSA certificates, Kerberos enc types, TLS\<1.3, IKEv1/weak DH groups; names ML-KEM, ML-DSA, SLH-DSA as target state
  Notes: Detection of other systems' crypto via adapters (AWS, Venafi, Sectigo, DigiCert, Cisco ISE, Active Directory, Keyfactor); not PQC in Axonius itself. Page updated 2026-10-19; says to ask Sales Engineer/TAM for latest PQC dashboards.
  [Source, vendor docs](https://docs.axonius.com/docs/post-quantum-cryptography-exposure-management) · [Announcement](https://www.axonius.com/newsroom/press-release/axonius-announces-general-availability-for-axonius-cyber-physical-assets)
- **Crypto inventory**. Models: Passive network key-exchange analysis and AD/Kerberos mapping. How to get it: not stated.
  What to do: Ask Axonius which data sources feed the passive key-exchange view and whether it is enabled on your tenant.
  Vendor's wording: Flags connections negotiating quantum-vulnerable key exchange; maps AD/Kerberos encryption types
  Notes: Vendor blog (co-written with AWS context): 'Passively analyze network key exchange to flag connections negotiating quantum-vulnerable algorithms'. Detection only. Blog also notes ACM/KMS ML-KEM/ML-DSA are AWS features, not Axonius.
  [Source, vendor announcement](https://www.axonius.com/blog/how-axonius-extends-pqc-readiness-across-aws-and-every-other-environment) · [Announcement](https://www.axonius.com/newsroom/press-release/axonius-announces-general-availability-for-axonius-cyber-physical-assets)
- **Crypto inventory**. Models: PQC Readiness Virtual Worker (AI Workforce). How to get it: turn on a setting.
  What to do: Open the Workforce Hub and run the PQC Readiness worker once certificate adapters are connected.
  Vendor's wording: Finds RSA, EC, DSA, EdDSA and DH certificates valid over 12 months; flags SHA-1/MD5 signatures and RSA keys under 2048 bits; AD certificate templates rated critical/high
  Notes: Docs: worker 'runs weekly, and it appears only when the system has certificate data'; 'reports readiness fractions and never a compliance verdict'. Detection of other systems' certificates, not PQC in Axonius. Page updated 2026-11-02. Press release names PQC Readiness as GA for Axonius Asset Cloud.
  [Source, vendor docs](https://docs.axonius.com/docs/using-the-workforce-hub) · [Announcement](https://www.axonius.com/newsroom/press-release/axonius-announces-general-availability-for-axonius-cyber-physical-assets)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Axonius Asset Cloud (Cyber Asset Management) (SaaS and customer-hosted web GUI / API)**: Certificate settings page (updated 2026-10-28) lists RSA-4096/SHA256 for generated CSRs and default self-signed cert; no ML-KEM, ML-DSA or hybrid mention. No Axonius docs or blog statement on PQC in product transport was found. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.axonius.com/docs/certificate-settings)
- **Axonius Asset Cloud (Cyber Asset Management) (Customer-hosted adapters (outbound connections))**: 'Allow legacy SSL cipher suites for adapters' is available only for customer-hosted on-premises instances. Turning it on weakens, not improves, adapter crypto. [Source, vendor docs](https://docs.axonius.com/docs/certificate-settings)
- **Axonius Asset Cloud (Cyber Asset Management) (Customer-hosted virtual appliance (on-premises/private cloud))**: Press release (July 16, 2020) says CAVP validation for use of the OpenSSL FIPS Object Module v2.0.16; this is classical crypto only and is an algorithm validation, not a PQC statement. Also see on-prem deployment page for architecture. [Source, vendor announcement](https://www.axonius.com/newsroom/press-release/axonius-added-dhs-cdm-apl-received-cavp-validation) · [KB or guide](https://docs.axonius.com/docs/on-premise-and-private-cloud-deployments)
- **Axonius Cloud Connectors / Compute Nodes (Compute Node relay to Primary Node)**: Doc says Compute Node relays to Primary Node 'with all traffic being encrypted across this protocol'; no algorithms or PQC stated. Applies to on-prem 6.1.34 and up requirements page. [Source, vendor docs](https://docs.axonius.com/docs/on-premise-and-private-cloud-deployments)
- **Axonius Federal Systems (Axonius Gov / FedRAMP) (Axonius Asset Cloud FedRAMP Moderate)**: Press release (April 10, 2025): FedRAMP Moderate achieved; next goals FedRAMP High and IL5. No PQC or FIPS 140-3 module statement on the page. [Source, vendor announcement](https://www.axonius.com/newsroom/press-release/fedramp-authorized)
- **Axonius SaaS Management (SaaS Management)**: The Axonius docs pages SaaS Applications Overview (https://docs.axonius.com/docs/saas-applications-overview), SaaS Applications and Managing SaaS Applications Discovery have no quantum, PQC, ML-KEM, TLS 1.3 or FIPS text in their content. Axonius's Post-Quantum Cryptography Exposure Management page (https://docs.axonius.com/docs/post-quantum-cryptography-exposure-management) covers finding quantum-vulnerable certificates, identities and network services, not PQC in Axonius's own connections, and does not mention SaaS Applications. [Source, vendor docs](https://docs.axonius.com/docs/certificate-settings)
- **Axonius Vulnerability Management (Vulnerability Management)**: The Axonius docs pages Vulnerabilities (https://docs.axonius.com/docs/vulnerabilities), Vulnerabilities Repository and Vulnerability Coverage Management have no quantum, PQC, ML-KEM, TLS 1.3 or FIPS text in their content. Axonius's Post-Quantum Cryptography Exposure Management page (https://docs.axonius.com/docs/post-quantum-cryptography-exposure-management) covers finding quantum-vulnerable assets, not PQC in this module's own connections. [Source, vendor docs](https://docs.axonius.com/docs/certificate-settings)
- **Axonius Asset Cloud (Cyber Asset Management) (Customer-hosted platform requirements (Primary and Compute nodes, 6.1.34 and up))**: Vendor lists: Intel Sandy Bridge or later Core / Tiger Lake or later Celeron-Pentium; AVX required for 6.1.34 and up; Docker 20.10.18 minimum; Ubuntu 22.04 LTS official, 24.04 LTS 'Not officially supported at this time'; Oracle Linux RHCK only (no UEK). These are platform limits, not a vendor statement that any host will not get PQC Readiness. Page does not say whether PQC Readiness is offered on customer-hosted; press release says 'for Axonius Asset Cloud'. No end-of-support or PQC exclusion list found. [Source, vendor docs](https://docs.axonius.com/docs/on-premise-and-private-cloud-deployments)
- **Axonius Network Inspector (Dell PowerEdge R250, R260, R650, R660 and Compulab Fitlet3 (hardened Linux))**: Specifications page (updated 2026-10-13) lists the five appliance models and SPAN throughput; no end-of-sale, end-of-support or PQC statement. Hardware is third-party Dell/Compulab; PQC blog row on passive key-exchange analysis does not name this device. [Source, vendor docs](https://docs.axonius.com/docs/network-inspector-specifications)
