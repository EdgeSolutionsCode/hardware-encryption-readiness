# Finding what you own

You cannot check gear against this repository until you know the model, part number and firmware version of what you run, and which cryptography it uses. NSA's December 2, 2026 advisory makes an inventory its first step and asks for "a simple list of products (make/model/patch level), owners, and where the algorithms are operationally used." CISA, NSA and NIST say the same in their quantum-readiness fact sheet: "Organizations should create a cryptographic inventory that offers visibility into how the organization leverages cryptography in its IT and OT systems."

Two parts, in this order:

1. A hardware and firmware list: what you own.
2. A cryptography inventory: what each thing actually negotiates.

Do the first for everything. Do the second first for internet-facing systems and the links that carry backups and replication (see [where to start](where-to-start.md)).

## Part 1: model, part number and firmware

Start from the systems that already keep this list. Compare them, because each misses something.

| Source | What it gives you | Source page |
|---|---|---|
| Your configuration management database (CMDB) or asset register | Owners, locations, purchase and support dates. Often stale on firmware. | |
| Microsoft Intune | Per-device manufacturer, product name, serial number and SMBIOS version for managed endpoints, with hardware inventory refreshed every seven days. Endpoints only. | [Device details](https://learn.microsoft.com/en-us/intune/device-management/inventory-and-status/device-details) |
| Microsoft Entra | A downloadable device list in CSV with model, operating system and version. No firmware. | [Manage devices](https://learn.microsoft.com/en-us/entra/identity/devices/manage-device-identities) |
| VMware ESXi hosts | Server model and vendor, plus the PCI device identifiers, to compare with Broadcom's compatibility guide. Check BIOS and firmware levels against it. | [Broadcom KB 313743](https://knowledge.broadcom.com/external/article/313743/) |
| Cisco Catalyst Center | An API call that exports the selected network devices to a file. | [Export device list](https://developer.cisco.com/docs/catalyst-center/export-device-list) |
| Cisco Meraki Dashboard | An organization inventory of all devices on any network in the organization, exportable to CSV. | [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) |
| FortiManager | The device list exports to CSV from the Device Manager table view. | [Importing and exporting device lists](https://docs.fortinet.com/document/fortimanager/7.4.9/administration-guide/282102) |
| Palo Alto Networks Panorama | A managed-devices summary with model, software version and serial number. | [Managed firewall information](https://docs.paloaltonetworks.com/ngfw/help/11-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information) |
| Dell OpenManage Enterprise | Firmware baselines with a compliance report across managed servers. | [Dell knowledge base](https://www.dell.com/support/kbdoc/en-us/000144728/how-to-create-a-firmware-baseline-and-update-firmware-in-dell-emc-openmanage-enterprise-ome?lang=en) |
| HPE OneView | A PowerShell cmdlet that builds a firmware compliance report and can export it to CSV. | [Show-OVFirmwareReport](https://hewlettpackard.github.io/POSH-HPEOneView-docs/10.00/cmdlets/servers/show-ovfirmwarereport) |
| Redfish (DMTF) | A standard server API. Its SoftwareInventory resource can list BIOS, BMC firmware and device firmware. Which models support it depends on the vendor. | [Redfish Resource and Schema Guide](https://www.dmtf.org/sites/default/files/standards/documents/DSP2046_2023.2.pdf) |

Whatever the source, record at least: vendor, model, part number, serial number, firmware or software version, quantity, role, location, owner, and end-of-support date. Switch to each vendor's own support portal for part numbers the consoles do not show.

The inventory template in this repository, `templates/inventory-template.csv`, holds those columns. The script `tools/match_inventory.py` matches a filled-in template against the vendor data and reports what each row means for you. Fill the template from the sources above, run the script, and check the result against the [buying checklist](buying-checklist.md) questions for anything marked as needing an upgrade.

## Part 2: the cryptography in use

A model list tells you what the device can do. It does not tell you what it does. For that you scan what systems offer, read what devices log, or inventory the software itself. The tools below do different jobs. We describe each from its own documentation and do not rank them.

### Free command-line checks

| Tool | What its documentation says it does |
|---|---|
| OpenSSL `s_client` | OpenSSL 3.5 and later offer the hybrid X25519MLKEM768 group first by default. The `-groups` option sets the groups a client offers, so you can test whether a server accepts one. Microsoft's FAQ says the negotiated group shows up in OpenSSL's output. [OpenSSL 3.5 notes](https://openssl-library.org/news/openssl-3.5-notes/), [SSL_CONF_cmd](https://raw.githubusercontent.com/openssl/openssl/openssl-3.5/doc/man3/SSL_CONF_cmd.pod) |
| testssl.sh | Checks a server on any port for TLS and SSL protocols, ciphers, key exchanges, curves and DH groups. Its changelog adds checks for post-quantum key exchange groups; confirm that your version has them. [testssl.sh](https://github.com/testssl/testssl.sh) |
| SSLyze | Analyzes a TLS server's settings, including post-quantum key exchanges and supported groups. [SSLyze](https://github.com/nabla-c0d3/sslyze) |
| OpenSSH `ssh -Q kex` | Lists the key exchange algorithms your own client supports. OpenSSH 10.0 made mlkem768x25519-sha256 the default, and 10.1 warns when a connection negotiates a key agreement that is not post-quantum. [Release notes](https://www.openssh.org/releasenotes.html), [ssh manual](https://man.openbsd.org/ssh.1) |
| nmap `ssl-enum-ciphers`, `ssh2-enum-algos` | List the ciphers and algorithms a server offers. The script pages do not mention post-quantum groups, so confirm that your nmap version reports them before relying on it. [ssl-enum-ciphers](https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html), [ssh2-enum-algos](https://nmap.org/nsedoc/scripts/ssh2-enum-algos.html) |

### Windows

Microsoft says hybrid ML-KEM key exchange in Schannel is off by default on Windows 11 and Windows Server 2025 and has to be turned on with Group Policy or the `Enable-TlsEccCurve` PowerShell command, after installing the update that adds it. Check the version and update level on each server. [Windows TLS 1.3 and post-quantum crypto FAQ](https://techcommunity.microsoft.com/blog/post-quantum-crypto-tech-blog/windows-tls-1-3-and-post-quantum-crypto-faq/4556389). For your internal certificate authority, `certutil -view` dumps issued certificates from the CA database, which lets you list the key and signature algorithms in use. [certutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/certutil)

### Scanners and crypto-inventory products

| Product | What its documentation says |
|---|---|
| Tenable Nessus | One plugin reports remote services that offer post-quantum ciphers. Another collects discovered ciphers and algorithms as machine-readable JSON. [Plugin 277653](https://www.tenable.com/plugins/nessus/277653), [plugin 277652](https://www.tenable.com/plugins/nessus/277652) |
| Qualys CertView | Reports PQC support per asset as Supported, Not Supported, Partial Support or Not Applicable. Its scan option has to be enabled, and agent-based scans cannot detect it. [PQC details](https://docs.qualys.com/en/certview/latest/assets_certificates/pqc_details.htm) |
| Palo Alto Networks Quantum-Safe Security | Uses firewalls as sensors reading decryption, traffic and tunnel logs, then builds an inventory with quantum-readiness labels. Needs Strata Cloud Manager and a license. [Quantum-Safe Security](https://docs.paloaltonetworks.com/network-security/quantum-security/administration/quantum-safe-security) |
| IBM Quantum Safe | Discovers cryptography across IT operations and code repositories, builds an inventory and generates cryptographic bills of materials. [IBM Quantum Safe](https://www.ibm.com/products/guardium-quantum-safe) |
| Keyfactor AgileSec | Finds TLS certificates, SSH keys, tokens, algorithms, protocols and cryptographic libraries, and builds a central inventory. [Introduction](https://docs.keyfactor.com/agilesec/latest/introduction) |
| SandboxAQ AQtive Guard | Collects cryptography use through tracers, scanners and a network analyzer. This page describes the original release. [Fundamentals](https://aqtiveguard.sandboxaq.com/docs/fundamentals/) |
| Cisco | Publishes a vendor-side readiness page, including a quantum readiness dashboard in Cisco IQ. It tells buyers to verify the mode that is actually negotiated. [Cisco PQC](https://www.cisco.com/site/us/en/about/why-cisco/secure-networking/post-quantum-cryptography.html) |

### Cryptographic bills of materials

A cryptographic bill of materials (CBOM) lists the cryptographic assets inside software: algorithms, keys, certificates and how they relate to components. CycloneDX defines the format. [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/). The open-source CBOMkit scans source code repositories and produces a CBOM; it reads source, so it does not show what a network appliance negotiates. [CBOMkit](https://github.com/cbomkit/cbomkit). Ask your software vendors for a CBOM. The vendor-question list from the Australian Cyber Security Centre, CISA and NSA (published July 2026, updated November 2026) includes that request.

CISA, NSA and NIST say cryptographic discovery tools "should be used to identify quantum-vulnerable algorithms" in network protocols and in assets on end-user systems and servers, including applications and libraries. CISA's strategy for automated discovery and inventory tools explains how federal agencies approach it. [Strategy](https://www.cisa.gov/resources-tools/resources/strategy-migrating-automated-post-quantum-cryptography-discovery-and-inventory-tools).

## What a scan cannot tell you

A scan shows what a service offers or negotiates today. It does not show the firmware signing algorithm, the root of trust in the hardware, or whether a vendor can add PQC by update. Those come from the vendor. Take the list from part 1, mark the rows a scan cannot answer, and send them to the vendors with the [buying checklist](buying-checklist.md) questions.

## Sources

Sources checked December 3, 2026. Product names appear because the pages describe what each product does. Descriptions come from each vendor's own pages, not from independent testing. The list is not exhaustive or ranked.

- NSA advisory, "Immediate Actions to Push Toward Post-Quantum": <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF>
- CISA, NSA and NIST, "Quantum-Readiness: Migration to Post-Quantum Cryptography," August 21, 2023: <https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography>
- ASD's ACSC, CISA and NSA, "Post-quantum questions to ask your vendors," published July 2026, updated November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
- The product and standard pages linked in the tables above.
