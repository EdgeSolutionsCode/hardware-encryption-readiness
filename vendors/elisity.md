# Elisity

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/elisity.csv](../data/vendors/elisity.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Microsegmentation (policy enforcement)

- **Other**. Models: Elisity microsegmentation / Dynamic Policy Engine. From n/a. FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: Use microsegmentation only to limit exposure of crypto-vulnerable devices; migrate the traffic itself to post-quantum algorithms with the device or network vendor.
  Vendor's wording: n/a
  Notes: Vendor states Elisity 'does not encrypt, decrypt or alter traffic' and microsegmentation 'doesn't make vulnerable encryption quantum-resistant'; it limits which systems can reach devices that cannot migrate. Compensating control, not PQC. Elisity states it does not encrypt traffic, so no key exchange. The PQC readiness page and the PQC vendors blog publish no performance figure.
  [Source, vendor announcement](https://www.elisity.com/blog/post-quantum-cryptography-vendors)

## Planned or in preview

### Corporate (IonQ)

- **Other**. Models: Elisity (part of IonQ since acquisition closed). From n/a. Announced (November 4, 2026). FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: none announced.
  What to do: Ask Elisity or IonQ whether any PQC feature will ship in Elisity-managed components; none is documented today.
  Vendor's wording: n/a
  Notes: IonQ release says Elisity's CEO said IonQ will extend the Elisity platform 'to help them prepare for post-quantum cryptography' and customers can prioritize where to deploy IonQ's PQC and QKD solutions. No Elisity product feature or date given; existing deployments carry forward.
  [Source, vendor announcement](https://www.sec.gov/Archives/edgar/data/0001824920/000119312526449779/ionq-ex99_2.htm)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Quantum Posture

- **Crypto inventory**. Models: Elisity Quantum Posture (planned module); cloud service. From n/a. Announced (first half of 2027 (planned)). How to get it: not stated.
  What to do: Not available yet; plan on first half of 2027 at the earliest and use other tools for firmware and code cryptography.
  Vendor's wording: n/a (classifies observed traffic as quantum vulnerable / quantum ready / quantum safe)
  Notes: Page states 'Elisity Quantum Posture, planned for the first half of 2027' and that it 'will see the cryptography in observed traffic, not inside firmware or code'; asked 'Can Elisity show which assets use quantum-vulnerable cryptography?' answer 'Not yet.' Endpoints with too little evidence are marked insufficient evidence. Not a PQC implementation; it reports on other systems' crypto. Public statement only, no GA. Planned module only reports on observed traffic and performs no key exchange itself; the page does not define what quantum ready or quantum safe requires (no mention of ML-KEM or hybrid). Quantum Posture would run on 'capabilities already built into supported network infrastructure'. The PQC readiness page and the PQC vendors blog publish no performance figure.
  [Source, vendor announcement](https://www.elisity.com/zero-trust-microsegmentation/post-quantum-readiness) · [Announcement](https://www.elisity.com/blog/post-quantum-cryptography-vendors)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Cloud Control Center (Cloud Control Center (cloud-delivered console, dedicated instance per customer); cloud service)**: Elisity documents that the Virtual Edge performs a TLS handshake to the configured Cloud Control Center endpoint (show ccc-cert-details). No page found naming TLS version, cipher suites or any hybrid/PQC key exchange. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/51511251451412-Troubleshooting-Virtual-Edge-Offline-Issues)
- **Cloud Control Center (Cloud Control Center; cloud service)**: Elisity's PQC page says the platform does not change a system's encryption and makes no claim that its own console or admin access uses ML-KEM/ML-DSA. No FIPS 140 validation found. [Source, vendor docs](https://www.elisity.com/zero-trust-microsegmentation/post-quantum-readiness)
- **Virtual Edge (Virtual Edge (hypervisor-hosted VM or switch-hosted container))**: Virtual Edge connects outbound to Cloud Control Center over TLS (documented only as a certificate handshake). No PQC or hybrid key exchange documented. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/51511251451412-Troubleshooting-Virtual-Edge-Offline-Issues)
- **Virtual Edge (Virtual Edge (SSH to onboarded switches))**: Visibility VEN requirements say the Virtual Edge reaches the switch over SSH 'using the default SSH cipher set'; legacy ciphers need Elisity Support. No PQC SSH key exchange documented. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **IdentityGraph (Elisity IdentityGraph; cloud service)**: Correlates identity, endpoint, CMDB, IoT and cloud context per asset. Page contains no mention of TLS, encryption or quantum. Connectors to third-party sources (AD, ISE, ServiceNow, SIEM) have no documented PQC support. [Source, vendor docs](https://www.elisity.com/integration)
- **Cisco Catalyst (Virtual Edge host) (Catalyst 9300 Series; 9300X Series; 9300L Series; 9300LM Series; 9350 Series; 9400 Series (can host the Virtual Edge container); as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix) · [KB or guide](https://support.elisity.com/hc/en-us/articles/15541796673300-Onboarding-Cisco-Switches-as-Virtual-Edge-Nodes)
- **Cisco Catalyst / IE (Virtual Edge Node) (Catalyst 9200, 9200CX, 9200L, 9300, 9300X, 9300L, 9350, 9400, 9500, 9600, 3850, 3650, IE3400 Series, Catalyst 9800 Series Wireless Controller; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. Catalyst 3850 and 3650 start at 3.07.05E. These are the switch software versions Elisity supports; they do not mark PQC support. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix) · [KB or guide](https://support.elisity.com/hc/en-us/articles/15541796673300-Onboarding-Cisco-Switches-as-Virtual-Edge-Nodes)
- **Juniper (Virtual Edge Node) (EX4100; EX4400; QFX5120 (32C, 48Y); EX4650; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **HPE Aruba AOS-CX (Virtual Edge Node) (HPE Aruba 6200 Series; 6300 Series; 6400 CX Series; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **HPE Aruba AOS-S (Virtual Edge Node) (HPE Aruba 2530 Series; 2930 Series; 3810 Series; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **Arista (Virtual Edge Node) (CCS-720XP-48Y6-F, CCS-720XP-48ZC2-F, CCS-720XP-96ZC2, DCS-7050SX3-48YC8, DCS-7010TX-48 and other 720/750/755/7050/7300X3/7280R3 models; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **Hirschmann (Virtual Edge Node) (OS2x Octopus 2; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. Elisity states no minimum version for this hardware. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
- **Palo Alto Networks (firewall integration) (VM Series; NGFW; Panorama; as listed in matrix)**: Third-party hardware supported by Elisity as a managed switch/firewall; PQC capability (SSH, management plane, MACsec) is set by the switch vendor, and the Elisity matrix says nothing about it. Virtual Edge manages these over SSH/API. Min version = Elisity's recommended code for Elisity support, not a PQC minimum. [Source, vendor docs](https://support.elisity.com/hc/en-us/articles/15540856958740-Hardware-Compatibility-Matrix)
