# Post-quantum readiness by vendor

Which of the IT gear you already run can use post-quantum cryptography (PQC), and what has to change first? This repository answers that product by product for <!-- BEGIN GENERATED: vendor-count -->140<!-- END GENERATED: vendor-count --> vendors and open-source projects: network and security appliances, servers, storage, backup, operating systems, cloud services, key managers, certificate authorities, and the libraries and browsers underneath them. Every finding links to its source.

## Check your gear

Vendors change PQC support often. Use this list to find where to look and what to ask, then confirm with the vendor's own documentation. Where the two differ, the vendor's documentation wins.

1. Find the vendor in the [vendor table](#vendors) and open its page. A vendor page lists what is available now, what is planned or in preview, which models and versions can't be upgraded, and what to ask the vendor, with the source for each finding.
2. To check a whole inventory, list your gear in [templates/inventory-template.csv](templates/inventory-template.csv) and run:

   ```
   python3 tools/match_inventory.py your-inventory.csv
   ```

   It runs on your own machine with Python 3.8 or later and sends nothing anywhere. Each line gets one answer, with the product row and source behind it:

   | Answer | Meaning |
   |---|---|
   | ready | Your version has PQC, and there is nothing to turn on. |
   | enable | Your version has PQC, but it has to be turned on. |
   | update | A software or firmware update adds PQC. |
   | replace | This model or version will not get PQC: the sources say it needs newer hardware, or it is end of life. |
   | unknown | Nothing here settles it. Ask the vendor. |

   A row whose key exchange is classical, or post-quantum but not ML-KEM, is never ready. The matcher works from model names and version numbers, so check each match against its source. [Finding what you own](docs/inventory.md) shows how to collect the model, part number and firmware version of each device, and how to find the cryptography it uses.
3. Before you buy, renew or extend support, work through the [buying checklist](docs/buying-checklist.md). [Reading vendor claims](docs/reading-vendor-claims.md) gives two tests for any "quantum-safe" or "quantum-ready" claim.

## Why now

On December 2, 2026, the NSA urged federal agencies and contractors responsible for National Security Systems to "immediately accelerate" their transition to PQC, citing rapid advances in AI. The same day, the NSA, CISA and the Office of the National Cyber Director said in a joint statement that AI companies had disclosed discoveries that affect some cryptography in use today, and that their current assessment is that these advances "do not present an immediate and widespread threat to that cryptography." The NSA did not say what prompted the new urgency, and its guidance leaves the lattice-based standards, ML-KEM and ML-DSA, unchanged ([Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/), [The Record](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)).

Days earlier, Anthropic said one of its internal Claude models had found a way to crack a decades-old mathematics problem critical to post-quantum cryptography, and that the finding poses no immediate threat to today's computer systems. Shortly after the NSA's announcement, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle said in a joint statement that they support the government's guidance to move to the NIST PQC standards "and to accelerate the migration as soon as possible" ([CNBC](https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html), [The Record](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)).

[Where to start](docs/where-to-start.md) puts the work in order. [Deadlines that apply](docs/deadlines.md) lists the US government dates, each with the page it comes from.

## What the US government recommends

US guidance agrees on a short list. Most of it binds federal agencies and national security systems; for everyone else it is the best public guidance. Each step links to the official page.

1. Inventory what you run and the cryptography it uses: make, model, patch level and algorithms ([NSA advisory](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF), [CISA fact sheet](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography)).
2. Prioritize by how long the data must stay secret and how exposed the system is ([NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)).
3. Make TLS 1.3 the baseline and turn on post-quantum key exchange where a product offers it ([NSA advisory](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF), [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)).
4. Ask vendors for dated PQC roadmaps ([ACSC, CISA and NSA vendor questions](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)).
5. Build PQC into procurement: CISA says to buy only PQC-capable products in categories where they are widely available ([CISA product categories](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards)).
6. Hybrid: NIST calls hybrid ML-KEM in TLS a practical path. NSA does not require it and warns that a "hybrid" label alone proves nothing ([NSA CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF)).

More: [government guidance](docs/government-guidance.md), [where to start](docs/where-to-start.md), [deadlines](docs/deadlines.md).

## Guides

- [Where to start](docs/where-to-start.md): the work in order, and the two steps to start this month.
- [Deadlines that apply](docs/deadlines.md): US government dates, each with the page it comes from.
- [Government guidance](docs/government-guidance.md): what the US government recommends, with official links.
- [Reading vendor claims](docs/reading-vendor-claims.md): two tests for any "quantum-safe" or "quantum-ready" claim.
- [Buying checklist](docs/buying-checklist.md): what to ask before you buy, renew or extend support.
- [Finding what you own](docs/inventory.md): how to list the model, part number and firmware version of each device, and find the cryptography it uses.

## What we found

<!-- BEGIN GENERATED: status-counts -->
| Status | Vendors | Meaning |
|---|---|---|
| Shipping in part | 69 | At least one generally available product has a PQC feature. Detection tooling does not count. |
| Planned or in preview | 15 | No generally available PQC feature, but a preview or an announced plan. |
| Detection tooling only | 5 | Sells tooling that finds classical cryptography, but no PQC was found in the products themselves. |
| No public position found | 51 | No PQC feature, plan or detection tooling found in public sources. |
<!-- END GENERATED: status-counts -->

A product row is post-quantum ready when its session keys come from ML-KEM, alone or in a hybrid with a classical algorithm such as X25519. AES-256 over a classical key exchange is not post-quantum ready, whatever the datasheet calls it.

### More PQC is opt-in than on by default

Among generally available PQC product rows, opt-in outnumbers on by default, in network and security products as elsewhere. The counts are under [How this list was built](#how-this-list-was-built). Chrome, Firefox, OpenSSL 3.5 and OpenSSH 10 turn hybrid ML-KEM on by default. Fortinet's solution brief says Diffie-Hellman combined with PQC is the default for IPsec, but its administration guide shows no PQC key exchange until additional key exchange (addke) groups are configured ([Fortinet](vendors/fortinet.md)).

### PQC and FIPS mode often don't mix

Microsoft, Red Hat, Cisco, Fortinet, Palo Alto Networks, Juniper Networks, NetApp, Veeam, Broadcom and others have at least one PQC feature that FIPS mode turns off or blocks. Thales, Entrust, Sophos, IBM and others have PQC code that sits outside the FIPS-validated module or waits on validation. If you run FIPS mode for compliance, check these rows first.

### Some post-quantum key exchange is not ML-KEM

NetBackup 11.0 and Commvault use pre-standard Kyber. OpenSSH 9.0 through 9.8 default to sntrup761x25519, and Juniper's Junos OS supports it for SSH. Neither interoperates with ML-KEM, so when the other side's only post-quantum option is ML-KEM, the session falls back to classical key exchange. Ask whether an update moves the product to ML-KEM.

### A quantum-safe label often covers less than it sounds

Palo Alto Networks defines "Quantum-Ready" as hardware and software able to run PQC "even if those protocols are not yet activated." Dell's support article calls iDRAC10's AES-256 encryption "quantum safe" without naming a key-exchange algorithm, and AES-256 alone does not make a session post-quantum ready. Gaps like these are recorded as a claim check on the row, next to its source ([Palo Alto Networks](vendors/palo-alto-networks.md), [Dell](vendors/dell.md)).

### Hardware PQC is rare outside HSMs, and few vendors publish what it costs

In this data, Cisco is the only network vendor that says its PQC key exchange runs in dedicated hardware: the Secure Network Processor in the 8000 Series Secure Routers ([Cisco migration guide](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/Quantum-Ready-Migration-Guide.html)). Cisco expects "zero throughput and tunnel scale impact," though setting up a tunnel can take some extra processing ([Cisco FAQ](https://www.cisco.com/c/en/us/products/collateral/networking/sdwan-routers/8000-secure-routers/8000-secure-router-pqc-faq.html)). Other network products with PQC key exchange run it in software or do not say where it runs. The other rows marked as hardware are mostly HSMs and key managers, IBM Z and IBM Power crypto hardware, storage, Fibre Channel adapters, and optical and link encryption.

The only vendor-published measurement of ML-KEM's cost in this data is Microsoft's: X25519MLKEM768 against X25519 is "about a 3%-6% latency delta and less than 1% CPU hit" in its tests ([Microsoft FAQ](https://techcommunity.microsoft.com/blog/post-quantum-crypto-tech-blog/windows-tls-1-3-and-post-quantum-crypto-faq/4556389)). The figure of about 25% CPU overhead for NetScaler comes from an [independent consultant's post](https://www.julianjakob.com/netscaler-performance-impact-for-post-quantum-cryptography-pqc/) of August 18, 2026, which attributes it to Citrix's internal benchmarks. Citrix has not published a figure.

### On servers and PCs, PQC firmware signing comes with new hardware

HPE ships LMS-signed firmware and ML-DSA certificates on ProLiant Gen12 servers with iLO 7; nothing public says servers with iLO 6, including some Gen12 models, will get them. HP Inc's LMS firmware verification needs a business PC with its 5th generation Endpoint Security Controller. Dell has announced LMS-signed PowerEdge firmware without naming models. HSMs are different: Entrust, Thales and Utimaco add PQC to current HSM models through firmware updates.

## What can't be upgraded

Models and versions that will not get PQC as installed. A row is listed here when the vendor says the model or version will not get PQC, when the vendor's supported-models list for its PQC release leaves the model out, when the product is end of life, or when the vendor's sources point to newer hardware. Some rows are versions that a software update fixes. Each vendor page says which applies and what to do.

<!-- BEGIN GENERATED: cannot-upgrade -->
488 product rows from 101 vendors. Each vendor's page lists every model, what to do and the source.

- **Akamai**: Akamai delivery (Property Manager) (Non-secure (HTTP-only) hostnames); Akamai delivery (CPS edge certificates) (Certificates with TLS 1.3 disabled in deployment settings); Akamai delivery (Property Manager) (Origin types other than 'Your Origin'); and 1 more. [Every model and its source](vendors/akamai.md#cant-be-upgraded)
- **APCON**: IntellaFlex blades (3000 series) (IntellaFlex blades incl. EdgeSwitch and more); HyperEngine bundles (3000 series); Packet Controller blades; and 6 more. [Every model and its source](vendors/apcon.md#cant-be-upgraded)
- **Apple**: Apple operating systems (iPhone XS, iPhone XS Max, iPhone XR, iPad 7th generation); Apple operating systems (Mac models on Apple's macOS Sequoia list but not on its macOS Tahoe 26 list). [Every model and its source](vendors/apple.md#cant-be-upgraded)
- **AppViewX**: AVX ONE (all products) (Versions 2023.1 and earlier); AVX ONE (all products) (Version 2024.0 (released November 18, 2024)); AVX ONE PKI (PKIaaS) (HSM-protected CA keys for PQC/Composite CAs); and 1 more. [Every model and its source](vendors/appviewx.md#cant-be-upgraded)
- **Arcserve**: Arcserve UDP Appliance (Arcserve UDP 9000 Series); Arcserve OneXafe (OneXafe 4500 Series). [Every model and its source](vendors/arcserve.md#cant-be-upgraded)
- **Arctera**: Backup Exec (Backup Exec 23.0 and earlier (22.x, 21.x, 20.x, 16.x, 15.x)); Enterprise Vault Complete (Enterprise Vault, Discovery Accelerator, Surveillance) (Enterprise Vault 14.3 and earlier (14.0 to 14.3, 12.x)); InfoScale (legacy Storage Foundation / InfoScale) (InfoScale 7.4.3 and Storage Foundation 5.1 / 5.1 SP1); and 4 more. [Every model and its source](vendors/arctera.md#cant-be-upgraded)
- **Arctic Wolf**: MDR / Aurora platform (Physical Sensor AWN200 series (AWN200)); Arctic Wolf Agent (MDR, Managed Risk) (Arctic Wolf Agent on Windows Server 2012 / 2012 R2); Arctic Wolf Agent (MDR, Managed Risk) (Arctic Wolf Agent on macOS 11 and 12). [Every model and its source](vendors/arctic-wolf.md#cant-be-upgraded)
- **Arista Networks**: EOS (end of software support) (DCS-7050X and 7050X2 series, first-generation 7300X series and more); EOS (end of software support) (DCS-7280R and 7280R2 series, DCS-7500R and 7500R2 series and more); EOS (end of software support) (DCS-7260X and DCS-7320X series); and 4 more. [Every model and its source](vendors/arista.md#cant-be-upgraded)
- **AvePoint**: AvePoint tyGraph (legacy platform) (Legacy tyGraph platform); AvePoint Cloud Archiving; AvePoint DocAve Server 6 (on-premises, retired modules) (DocAve Server 6 modules: High Availability and more); and 1 more. [Every model and its source](vendors/avepoint.md#cant-be-upgraded)
- **AWS**: AWS Transfer Family (TransferSecurityPolicy-PQ-SSH-Experimental-2023-04 and TransferSecurityPolicy-PQ-SSH-FIPS-Experimental-2023-04); Amazon CloudFront (Viewers using TLS 1.2 or earlier); Elastic Load Balancing (Classic Load Balancer (CLB)); and 4 more. [Every model and its source](vendors/aws.md#cant-be-upgraded)
- **Backblaze**: Computer Backup / Business Backup (Client on Windows 7, Windows 8, Windows 10 32-bit and more); B2 Cloud Storage (Clients limited to TLS 1.0 or TLS 1.1). [Every model and its source](vendors/backblaze.md#cant-be-upgraded)
- **Barracuda**: CloudGen Firewall (F18 Rev. A); CloudGen Firewall (F400 Rev. A, F400 Rev. B); CloudGen Firewall (F600 Rev. A, F600 Rev. B, F600 Rev. C); and 13 more. [Every model and its source](vendors/barracuda.md#cant-be-upgraded)
- **Broadcom**: Brocade Fibre Channel (Brocade X6-4/X6-8 Director chassis and G620 Switch); VMware Avi Load Balancer (VMware Avi Load Balancer Service Engines on Intel QAT-based hosts); VMware Avi Load Balancer (VMware Avi Load Balancer deployments with FIPS enabled). [Every model and its source](vendors/broadcom.md#cant-be-upgraded)
- **Cato Networks**: Cato Socket (X1500A); Cato Socket (X1700A). [Every model and its source](vendors/cato-networks.md#cant-be-upgraded)
- **Check Point**: Quantum Security Gateway (23500, 23800, 23900); Quantum Security Gateway (15400, 15600); Quantum Security Gateway (6500, 6800); and 4 more. [Every model and its source](vendors/check-point.md#cant-be-upgraded)
- **Cisco**: Catalyst 9800 / CW9800 wireless (IOS XE) (Cisco CW9800H1, CW9800H1-MCG, CW9800H2, CW9800M, CW9800L and more); Cisco ISR 4000 (IOS XE) (Cisco ISR 4000 Series (ISR4K)); Cisco ASR 1000 (IOS XE) (Cisco ASR 1000 Series (ASR1K) and more); and 1 more. [Every model and its source](vendors/cisco.md#cant-be-upgraded)
- **Citrix**: NetScaler MPX (NetScaler MPX 5500 and MPX 7500); NetScaler MPX (NetScaler MPX 9700); NetScaler MPX (NetScaler MPX 11500); and 4 more. [Every model and its source](vendors/citrix.md#cant-be-upgraded)
- **Claroty**: Continuous Threat Detection (CTD) (CTD software 5.1.x and earlier and more); xDome Secure Access (SRA) (xDome Secure Access 4.0.2 and earlier (3.x, 4.0.x)). [Every model and its source](vendors/claroty.md#cant-be-upgraded)
- **Cleo**: Cleo Clarify (Cleo Clarify 4.x). [Every model and its source](vendors/cleo.md#cant-be-upgraded)
- **Cloudflare**: CDN / proxy (all plans) (Authenticated Origin Pulls at global level with ML-DSA); Cloudflare One (Zero Trust) (Cloudflare One Client on WireGuard tunnel protocol); Cloudflare One (Zero Trust) (Cloudflare One Client older than the minimum versions); and 1 more. [Every model and its source](vendors/cloudflare.md#cant-be-upgraded)
- **Cohesity**: NetBackup Appliance (NetBackup Appliance 5230); NetBackup Appliance (NetBackup Appliance 5330); NetBackup (NetBackup 7.0, 7.1, 7.5, 7.6, 7.7 through 7.7.3, 8.0 and more); and 14 more. [Every model and its source](vendors/cohesity.md#cant-be-upgraded)
- **Commvault**: Commvault HyperScale X (HyperScale 1.5 Appliance); Commvault Cloud / Platform Release (CommServe, MediaAgent, clients) (Commvault Platform Release 2024 (11.34), 2023E (11.32) and more); Commvault HyperScale X (HyperScale 1.5 Reference Architecture); and 3 more. [Every model and its source](vendors/commvault.md#cant-be-upgraded)
- **CTERA**: CTERA Edge Filer (X Series Edge Filers XC600, XC600H, XC1200, XC1200H); CTERA Edge Filer (C200 and C400 Edge Filers (x86)); CTERA Edge Filer (C800 and C800+ Edge Filers); and 2 more. [Every model and its source](vendors/ctera.md#cant-be-upgraded)
- **CyberArk**: CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Servers on Windows Server 2012); CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Trust Protection Platform 22.4 and earlier); CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (CAPI-generated ML-DSA certificates used for IIS or TLS bindings); and 1 more. [Every model and its source](vendors/cyberark.md#cant-be-upgraded)
- **Delinea**: Secret Server (on-premises) (Secret Server 11.5.x and earlier). [Every model and its source](vendors/delinea.md#cant-be-upgraded)
- **Dell**: PowerEdge servers (Emulex SecureHBA) (Broadcom Emulex LPe38102 64G SecureHBA); PowerEdge servers (Emulex SecureHBA) (Emulex LPe37102 SecureHBA 32GFC dual-port (Dell-branded)); PowerStore (PowerStore systems and Fibre Channel cards other than PowerStore Gen 3 32/64 Gb FC network cards). [Every model and its source](vendors/dell.md#cant-be-upgraded)
- **DigiCert**: DigiCert Private CA (DigiCert ONE) (Private CA with Thales SafeNet Luna HSM below firmware 7.9); DigiCert Private CA (DigiCert ONE) (Private CA in non-US DigiCert ONE data centers); DigiCert Trust Lifecycle Manager (DigiCert Trust Assistant on Windows 10 and earlier Windows); and 1 more. [Every model and its source](vendors/digicert.md#cant-be-upgraded)
- **Druva**: Druva Data Resiliency Cloud - Endpoints (inSync Client for Windows, 32-bit builds); Druva Data Resiliency Cloud - Endpoints (inSync Client for macOS Catalina 10.15 and more); Druva Data Resiliency Cloud - Endpoints (inSync Client for Linux on CentOS (5.9.3 and 5.9.0 GovCloud)); and 2 more. [Every model and its source](vendors/druva.md#cant-be-upgraded)
- **Entrust**: nShield HSM (nShield Solo+ and Connect+); nShield HSM (nShield Solo XC and Connect XC on firmware 12.72.x and 12.60.15); nShield HSM (nShield 5s and 5c on FIPS 140-3 validated firmware 13.2.4 and 13.4.5); and 1 more. [Every model and its source](vendors/entrust.md#cant-be-upgraded)
- **Ericsson Cradlepoint**: AER series routers (AER2200); AER series routers (AER1600 Router (AER1600 Series)); E-series enterprise routers (E300-C7C and E300-C7D); and 3 more. [Every model and its source](vendors/ericsson-cradlepoint.md#cant-be-upgraded)
- **Extreme Networks**: ExtremeWireless WiNG (WiNG 7.9.7.0); Summit X440-G2 (ExtremeXOS) (X440-G2-12t-10GE4, X440-G2-12p-10GE4, X440-G2-24t-10GE4 and more); Summit X450-G2 (ExtremeXOS) (X450-G2-24t-GE4-Base, X450-G2-24p-GE4-Base and more); and 11 more. [Every model and its source](vendors/extreme-networks.md#cant-be-upgraded)
- **F5**: BIG-IP TMOS (LTM) (iSeries, VIPRION); BIG-IP TMOS (vCMP) (vCMP guests on iSeries and VIPRION); BIG-IP Next; and 3 more. [Every model and its source](vendors/f5.md#cant-be-upgraded)
- **FireMon**: Security Manager (FMOS platform) (FMOS Feature release 2025.2.x); Security Manager (FMOS platform) (FMOS Enterprise release 2025.1.x). [Every model and its source](vendors/firemon.md#cant-be-upgraded)
- **Forcepoint**: Forcepoint NGFW appliances and Network Security Platform software (Per-model end of sale and end of support dates). [Every model and its source](vendors/forcepoint.md#cant-be-upgraded)
- **Fortinet**: FortiGate / FortiOS (FG-60E, FG-60E-DSL, FG-60E-DSLJ, FG-60E-POE, FG-61E, FWF-60E and more); FortiGate / FortiOS (FG-80E, FG-80E-POE, FG-81E, FG-81E-POE); FortiGate / FortiOS (FG-90E, FG-91E); and 14 more. [Every model and its source](vendors/fortinet.md#cant-be-upgraded)
- **Fortra**: Globalscape EFT (EFT 8.2.x (8.2.0.46, 8.2.1.37 through 8.2.1.409)); Globalscape EFT (EFT 8.1.x and earlier (8.1.0.16 and 8.0.x, 7.x)); Globalscape EFT (DMZ Gateway 3.5 and earlier); and 3 more. [Every model and its source](vendors/fortra.md#cant-be-upgraded)
- **Fujitsu**: PRIMERGY servers (iRMC) (PRIMERGY M5 generation: CX2550 M5, CX2560 M5, CX2570 M5 and more); PRIMERGY servers (iRMC) (PRIMERGY M4 generation and earlier: CX2550/CX2560/CX2570/CX400 M4 and more). [Every model and its source](vendors/fujitsu.md#cant-be-upgraded)
- **Gigamon**: GigaVUE-OS / GigaSMART inline TLS/SSL decryption (GigaVUE HC Series) (GigaVUE-HC2); GigaVUE-OS / GigaSMART inline TLS/SSL decryption (GigaVUE HC Series) (GigaSMART Gen 2 modules, Inline SSL flex configuration and more); GigaVUE-OS FIPS 140-3 mode (Gen 3 GigaSMART inline TLS/SSL) (GigaVUE-HC1, GigaVUE-HC3 (Gen 2 or Gen 3 modules) and more); and 2 more. [Every model and its source](vendors/gigamon.md#cant-be-upgraded)
- **GitLab**: GitLab self-managed FIPS releases and GitLab Dedicated for Government (FIPS Omnibus and Helm images, Dedicated for Government). [Every model and its source](vendors/gitlab.md#cant-be-upgraded)
- **Google Chrome and Chromium**: Chrome desktop (Windows 7, Windows 8/8.1, Windows Server 2012 and more); Chrome desktop (macOS 12 Monterey and older); Chrome for Android (Android 9 and older); and 3 more. [Every model and its source](vendors/chrome-chromium.md#cant-be-upgraded)
- **Google Cloud**: Cloud Load Balancing (Load balancer to backend (backend service TLS)). [Every model and its source](vendors/google-cloud.md#cant-be-upgraded)
- **HashiCorp Vault**: Vault Community Edition 1.x (Vault Community 1.19.x (last 1.19.5, May 30, 2025) and more); Vault Community and Vault Enterprise (self-managed) (Vault 1.18.x and earlier and more); Vault PKI and Transit (Vault 1.x lines) (Vault Enterprise 1.19.x (LTS), 1.20.x, 1.21.x). [Every model and its source](vendors/hashicorp-vault.md#cant-be-upgraded)
- **HP Inc**: HP business PCs. [Every model and its source](vendors/hp-inc.md#cant-be-upgraded)
- **HPE**: HPE ProLiant servers (iLO 8) (HPE ProLiant DL525 Gen13, HPE ProLiant DL585a Gen13 and more). [Every model and its source](vendors/hpe.md#cant-be-upgraded)
- **HYCU**: HYCU R-Cloud Hybrid Cloud Edition (formerly HYCU Protégé for Enterprise Cloud) controller, release 5.1.x (5.1.x (GA 2025-01-08)). [Every model and its source](vendors/hycu.md#cant-be-upgraded)
- **IBM**: IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11) (IBM z15); IBM Z / LinuxONE: Crypto Express HSM (CCA and EP11) (Crypto Express7S (carry-forward on z17; z16, z15)); IBM Z / LinuxONE (IBM z14 and earlier); and 4 more. [Every model and its source](vendors/ibm.md#cant-be-upgraded)
- **Imperva**: WAF Gateway (On-Prem WAF, formerly SecureSphere) (Appliances M110, X1010, X2010 (end-of-life)); WAF Gateway (On-Prem WAF, formerly SecureSphere) (Appliances M160, X2510, X4510, X6510, X8510 and more); WAF Gateway (On-Prem WAF, formerly SecureSphere) (Appliances M120, X1020, X2020 (end-of-sale)); and 2 more. [Every model and its source](vendors/imperva.md#cant-be-upgraded)
- **Imprivata**: Enterprise Access Management (OneSign), SSO (Imprivata G3 appliance); Enterprise Access Management (OneSign), SSO (Imprivata G2 appliance). [Every model and its source](vendors/imprivata.md#cant-be-upgraded)
- **Infoblox**: Infoblox Hardware appliances (Trinzic) (PT-1405, PT-2205, PT-2205-10GE, IB-4030-10GE); NIOS (NIOS 8.6.0, 8.6.1, 8.6.2, 8.6.3, 8.6.4); NIOS (NIOS 9.0.0, 9.0.1, 9.0.2, 9.0.3, 9.0.4, 9.0.5); and 3 more. [Every model and its source](vendors/infoblox.md#cant-be-upgraded)
- **Ivanti**: Connect Secure (ICS) (ISA6000, ISA8000 hardware appliances). [Every model and its source](vendors/ivanti.md#cant-be-upgraded)
- **Jamf**: Jamf Pro (Jamf Pro 11.34.0 managed-device OS compatibility). [Every model and its source](vendors/jamf.md#cant-be-upgraded)
- **JFrog**: Pipelines (JFrog Pipelines); Release Lifecycle Management (RLM) (Release Bundle v2 promotion and RLM signing). [Every model and its source](vendors/jfrog.md#cant-be-upgraded)
- **Juniper Networks**: Junos OS - SRX Series firewalls (SRX1500); Junos OS - SRX Series firewalls (SRX4100); Junos OS - EX Series (EX3400, EX3400-VC); and 7 more. [Every model and its source](vendors/juniper.md#cant-be-upgraded)
- **Keyfactor**: EJBCA Hardware Appliance (Legacy EJBCA Hardware Appliance (3.x line, 3.17 last)); EJBCA Enterprise (self-managed CA) (EJBCA Enterprise software); EJBCA Enterprise and Community (older releases) (EJBCA 9.0 and earlier (8.x, 7.x)); and 3 more. [Every model and its source](vendors/keyfactor.md#cant-be-upgraded)
- **Lenovo**: ThinkSystem option (Fibre Channel adapter) (ThinkSystem Emulex SecureHBA LPe37102 and LPe38102 in ThinkSystem V3 servers); ThinkSystem option (Fibre Channel adapter) (ThinkSystem Emulex SecureHBA LPe37102 and LPe38102 in withdrawn ThinkSystem V2 and more). [Every model and its source](vendors/lenovo.md#cant-be-upgraded)
- **Microsoft**: Windows crypto (client OS for Windows Server PQC) (PCs and VMs that do not meet Windows 11 requirements); Windows Server (Windows Server 2012 R2); Windows Server (Windows Server 2016); and 22 more. [Every model and its source](vendors/microsoft.md#cant-be-upgraded)
- **Mozilla Firefox and NSS**: Firefox ESR (ESR 115 on Windows 7, 8, 8.1); Firefox ESR (ESR 115 on macOS 10.12, 10.13, 10.14); Firefox ESR (ESR 140 (140.0esr June 24, 2025; final build 140.17.0)); and 2 more. [Every model and its source](vendors/mozilla-firefox-nss.md#cant-be-upgraded)
- **Nasuni**: Nasuni Edge Appliance (NEA) (NF-60, NF-200, NF-400, NF-440, NF-600); Nasuni Edge Appliance (NEA) (NF-50, NF-100 (Gen 2), NF-200 (Gen 1, Gen 2), NF-400 (Gen 2) and more). [Every model and its source](vendors/nasuni.md#cant-be-upgraded)
- **NetApp**: ONTAP (AFF A300, FAS8200); ONTAP (AFF A320, AFF A700s); ONTAP (AFF A200, FAS2650, FAS2620); and 1 more. [Every model and its source](vendors/netapp.md#cant-be-upgraded)
- **Netskope**: Netskope One Gateway (SD-WAN / edge router) (NSG-100 (iXEdge-100) appliance with 2.4GHz/5GHz WiFi); Netskope One Gateway (SD-WAN / edge router) (NSG-1000 (iXEdge-1000) appliance with 2.4GHz/5GHz WiFi); Netskope One Client (endpoint agent) (Client on operating systems past Netskope end-of-support: macOS 11 and more); and 1 more. [Every model and its source](vendors/netskope.md#cant-be-upgraded)
- **Netwrix**: Endpoint Protector (DLP) (Server 5.x legacy and more); Endpoint Protector (DLP) (Windows Client on Windows XP, 7, 8, Server 2008 and more); Endpoint Protector (DLP) (Windows Client on Windows 10 32-bit and more). [Every model and its source](vendors/netwrix.md#cant-be-upgraded)
- **Nokia**: SR OS ANYsec (7750 SR-1, 7750 SR-1 (FP5), 7750 SR-12e, 7750 SR-s); Nokia Quantum-Safe Networks optical (1830) (1830 PSS / PSS-x encrypting transponders under 1830 SMS key control); Nokia Quantum-Safe Networks optical (1830) (1830 PSI-M encrypting transponders); and 1 more. [Every model and its source](vendors/nokia.md#cant-be-upgraded)
- **NVIDIA**: cuPQC SDK (cuPQC-PK) (GPUs with CUDA architectures 70 and 75 (Volta, Turing)); Spectrum Ethernet switches (Cumulus Linux) (Non-Spectrum switches running Cumulus Linux 4.3.1 and later); BlueField DPU (BlueField-2 P-Series BF2500 and E-Series); and 4 more. [Every model and its source](vendors/nvidia.md#cant-be-upgraded)
- **Omnissa**: Horizon 7 (Horizon 7.13); Horizon 8 (Horizon 8 2012, 2103, 2106, 2111, 2203, 2206, 2209); Horizon Client (Horizon 8 Clients 2012, 2103, 2106, 2111, 2203, 2206); and 4 more. [Every model and its source](vendors/omnissa.md#cant-be-upgraded)
- **Opengear**: Resilience Gateway / ACM5000 / ACM5500 (ACM5000 and ACM5500 series); Infrastructure Manager / IM4200 (IM4200 series); Console Server / CM4100 / SD4000 / KCS6000 (CM4100 (CM41XX-SAC), SD4000 (SD4001, SD4002) and more); and 2 more. [Every model and its source](vendors/opengear.md#cant-be-upgraded)
- **OpenJDK**: OpenJDK (JDK upstream project) (JDK 24 (retired non-LTS)); OpenJDK (JDK upstream project) (JDK 22 and JDK 23 (retired non-LTS)); OpenJDK (JDK upstream project) (JDK 25 LTS 25.0.0 to 25.0.4). [Every model and its source](vendors/openjdk.md#cant-be-upgraded)
- **OpenSSH**: OpenSSH ssh/sshd (OpenSSH 7.x to 8.8 (before 8.9/9.0)); OpenSSH ssh/sshd (OpenSSH 9.0 to 9.8 (ML-KEM absent)); OpenSSH ssh/sshd (XMSS hash-based host/user keys (experimental)). [Every model and its source](vendors/openssh.md#cant-be-upgraded)
- **OpenSSL**: OpenSSL (3.6.x); OpenSSL (1.1.1); OpenSSL (3.0 (LTS)); and 5 more. [Every model and its source](vendors/openssl.md#cant-be-upgraded)
- **Oracle**: Oracle Database (Oracle Database 19c legacy cryptographic provider and release updates before 19.32); Oracle Database (Oracle Database client drivers: ODP.NET managed (Windows) and more). [Every model and its source](vendors/oracle.md#cant-be-upgraded)
- **Palo Alto Networks**: PAN-OS hardware firewalls (PA-220, PA-220R); PAN-OS hardware firewalls (PA-800 Series (PA-820, PA-850)); PAN-OS hardware firewalls (PA-3200 Series); and 12 more. [Every model and its source](vendors/palo-alto-networks.md#cant-be-upgraded)
- **Proofpoint**: Proofpoint Protection Server (PPS) on-prem (P370, P360, P350, P340, P320); Proofpoint Protection Server (PPS) on-prem (P665, P660, P650, P640, P620); Proofpoint Protection Server (PPS) on-prem (P860 / P860M, P850 / P850M, P845M, P840, P825 / P825M, P820). [Every model and its source](vendors/proofpoint.md#cant-be-upgraded)
- **Qualys**: Qualys Scanner Appliance (physical, end-of-support) (QGSA-2102-A1, QGSA-2100-B1, QGSA-2120-C1 and more); Qualys Cloud Agent (Cloud Agent (scan-based PQC detection)). [Every model and its source](vendors/qualys.md#cant-be-upgraded)
- **Quest Software**: Rapid Recovery (DL Series backup and recovery appliances); QoreStor (DR Series appliances (DR4100, DR6000, DR4300, DR6300)); KACE Systems Management Appliance (KACE SMA physical appliances (Dell 12G and 13G based)); and 7 more. [Every model and its source](vendors/quest-software.md#cant-be-upgraded)
- **Red Hat**: Red Hat Enterprise Linux (RHEL 10 on x86-64-v1 and x86-64-v2 CPUs); Red Hat Enterprise Linux (RHEL 7 (all minor releases, ELS add-on)); Red Hat Enterprise Linux (RHEL 6 and earlier); and 5 more. [Every model and its source](vendors/red-hat.md#cant-be-upgraded)
- **Rubrik**: Rubrik CDM (software, clusters) (CDM 6.0.0 and its 6.0.x minor/patch releases); Rubrik CDM (software, clusters) (Any CDM major release more than 18 months past general availability). [Every model and its source](vendors/rubrik.md#cant-be-upgraded)
- **Ruckus Networks**: ICX switches (FastIron) (ICX 7150/7250 (FIPS 140-3 cert #4843)); ICX switches (FastIron) (ICX 7250); ICX switches (FastIron) (ICX 7150 (all models)); and 4 more. [Every model and its source](vendors/ruckus.md#cant-be-upgraded)
- **Sectigo**: Sectigo Certificate Manager (SCM) - Private CA (Private PQC: customer-managed HSM or customer-hosted PQC CA); Sectigo Certificate Manager (SCM) - Private CA (Private PQC: browser-trusted (public trust) issuance). [Every model and its source](vendors/sectigo.md#cant-be-upgraded)
- **Securitas Healthcare**: Legacy Hugs, Kisses, Pedz and Passport (LonWorks/HPS platform) (Legacy Hugs, Pedz, Passport, LonWorks/HPS-based Kisses); Bed-Check fall management (Bed-Check monitors); T5a temperature tag (Environmental Monitoring). [Every model and its source](vendors/securitas-healthcare.md#cant-be-upgraded)
- **Snyk**: Snyk Learn (Post-quantum computing lesson (training content)). [Every model and its source](vendors/snyk.md#cant-be-upgraded)
- **SonicWall**: SonicOS firewalls (Gen 6) (SuperMassive 9200, SuperMassive 9400, SuperMassive 9600 and more); SonicOS firewalls (Gen 6 / 6.5) (NSA 2600, NSA 3600, NSA 4600, NSA 5600, NSA 6600, NSa 2650 and more); SonicOS firewalls (Gen 6.5) (NSsp 12400, NSsp 12800); and 2 more. [Every model and its source](vendors/sonicwall.md#cant-be-upgraded)
- **Sophos**: Sophos Firewall (SFOS) (XG Series hardware (for example XG 210)); Sophos Firewall (SFOS) (SG Series appliances running SFOS). [Every model and its source](vendors/sophos.md#cant-be-upgraded)
- **Sublime Security**: Sublime Platform (Self-hosted Docker Compose (sublime-platform repo)). [Every model and its source](vendors/sublime-security.md#cant-be-upgraded)
- **Supermicro**: Trusted Platform Module add-on (AOM-TPM-9672V and AOM-TPM-9672H / AOM-TPM-9672H-FIPS); Trusted Platform Module add-on (AOM-TPM-9672V / AOM-TPM-9672H on X14DBHM and X14SBHM). [Every model and its source](vendors/supermicro.md#cant-be-upgraded)
- **SUSE**: SUSE Linux Enterprise Server (SLES 16 on x86-64 CPUs below x86-64-v2); SUSE Linux Enterprise Server (SLES 16 on IBM Power below POWER10 (including POWER9)); SUSE Linux Enterprise Server (SLES 16 on IBM Z below z14); and 10 more. [Every model and its source](vendors/suse.md#cant-be-upgraded)
- **Symantec**: Edge SWG (formerly ProxySG), SGOS (SG300, SG600, SG900, SG9000 (legacy ProxySG hardware)); Edge SWG (formerly ProxySG), SGOS (VSWG-V100, MACH5 VA-5, VA-10, VA-15 and more). [Every model and its source](vendors/symantec-enterprise.md#cant-be-upgraded)
- **Synology**: RackStation XS series (DSM) (RS18016xs+, RS18017xs+, RS3617xs, RS3617RPxs, RS3617xs+ and more); RackStation Plus series (DSM) (RS2416+, RS2416RP+, RS2418+, RS2418RP+, RS2818RP+, RS818+ and more); RackStation Value series (DSM) (RS816, RS217); and 3 more. [Every model and its source](vendors/synology.md#cant-be-upgraded)
- **Tanium**: Tanium Platform (FIPS mode and more); Tanium Platform (Tanium Server Platform 7.5 (on-premises)); Tanium Platform (Tanium on-premises 2025H1 semiannual release); and 9 more. [Every model and its source](vendors/tanium.md#cant-be-upgraded)
- **Tenable**: Nessus (Nessus 10.8.x, 10.7.x and 10.6.x (End of Life)); Nessus Agent (Tenable Agent 10.8.x, 10.7.x and 10.6.x (End of Life)); Tenable Security Center (Tenable Security Center 6.4.x (End of Life)); and 3 more. [Every model and its source](vendors/tenable.md#cant-be-upgraded)
- **Thales**: Luna USB HSM G5 and Luna Backup HSM G5 (Luna USB HSM G5, Luna Backup HSM G5); Luna 8 Network HSM (Luna 100, Luna 150, Luna 190); Luna Network HSM and PCIe HSM (Luna 5 and 6) (Luna SA / Luna Network HSM 5 and 6, Luna PCIe HSM 5 and 6); and 2 more. [Every model and its source](vendors/thales.md#cant-be-upgraded)
- **Tintri**: Tintri VMstore (VMstore EC6000 series: EC6090, EC6075, EC6055, EC6030). [Every model and its source](vendors/tintri.md#cant-be-upgraded)
- **Trellix**: Network Security (NX) (x400 series (4th generation appliances) and NX 10550); Intrusion Prevention System (NS-series sensors; former McAfee Network Security Platform) (NS9100, NS9200, NS9300, NS9500, NS-5100, NS-5200, NS-3500). [Every model and its source](vendors/trellix.md#cant-be-upgraded)
- **Trend Micro**: TrendAI TippingPoint Security Management System (SMS) (TippingPoint SMS H3 XL HW); TrendAI TippingPoint TPS T-Series (TippingPoint 440T HW, TippingPoint 2200T HW). [Every model and its source](vendors/trend-micro.md#cant-be-upgraded)
- **TXOne Networks**: EdgeIPS (EdgeIPS Std, EdgeIPS LE and EdgeIPS Pro firmware 1.0 to 2.1); EdgeFire (EdgeFire Std firmware 1.0 to 2.0); EdgeOne (management console) (OT Defense Console - VA 1.0 to 1.5, EdgeOne 2.0 to 2.4); and 1 more. [Every model and its source](vendors/txone-networks.md#cant-be-upgraded)
- **Utimaco**: CryptoServer General Purpose HSM (older Se-Series, end of life) (Se12, Se52, Se500, Se1500 (PCIe card and LAN V5 appliance)). [Every model and its source](vendors/utimaco.md#cant-be-upgraded)
- **Varonis**: Varonis Data Security Platform (on-prem) (DatAdvantage, DataPrivilege, Data Classification Engine and more); Varonis Data Security Platform (self-hosted / on-prem) (All self-hosted versions). [Every model and its source](vendors/varonis.md#cant-be-upgraded)
- **Veeam**: Veeam Backup & Replication (Veeam Backup & Replication 11); Veeam Backup & Replication (Veeam Backup & Replication 12); Veeam Backup & Replication (Windows-based backup server on an OS not on the supported list). [Every model and its source](vendors/veeam.md#cant-be-upgraded)
- **Versa Networks**: Versa software lifecycle (VOS, Director, Analytics, Concerto, Titan) (Releases past end-of-life). [Every model and its source](vendors/versa-networks.md#cant-be-upgraded)
- **Wasabi**: Wasabi Hot Cloud Storage (Wasabi Client for Mac or Windows (desktop client)). [Every model and its source](vendors/wasabi.md#cant-be-upgraded)
- **WatchGuard**: Firebox network security (Fireware OS) (Firebox M270, M370, M470, M570, M670); Firebox network security (Fireware OS) (Firebox M4600, M5600); Firebox network security (Fireware OS) (Firebox T20, T20-W, T40, T40-W and more); and 4 more. [Every model and its source](vendors/watchguard.md#cant-be-upgraded)
- **Zerto**: Zerto for Hyper-V (legacy) (Zerto 9.7 for Hyper-V (with Windows ZVM)); Zerto Virtual Manager (Windows-based) (Windows-based ZVM for VMware vSphere/VCD and more); Zerto for VMware (older releases) (Zerto 9.7 and earlier for VMware vSphere); and 2 more. [Every model and its source](vendors/zerto-hpe.md#cant-be-upgraded)
- **Zscaler**: Zscaler Client Connector (Client Connector legacy releases: 1.x and 2.x (all OS) and more); Zscaler Private Access (ZPA) (App Connector and Private Service Edge on CentOS 7.x and more); Zscaler Authentication Bridge (ZAB) (ZAB hardware appliance). [Every model and its source](vendors/zscaler.md#cant-be-upgraded)
<!-- END GENERATED: cannot-upgrade -->

## Detection tooling

These products find where classical cryptography is in use. They add no PQC protection themselves.

<!-- BEGIN GENERATED: detection-tools -->
- [AppViewX](vendors/appviewx.md): AVX ONE CLM (CLM inventory (Server, Client, Code Signing, Root, Intermediate)), AVX ONE Quantum Trust Hub (QTH) (Quantum Trust Hub (CLM add-on module; standalone since Oct 2026)) and AVX ONE PQC Assessment Tool (PQC Assessment Tool (CBOM generator)). Status of its own products: shipping in part.
- [Cato Networks](vendors/cato-networks.md): Cato SASE Cloud (TLS Inspection PQC logging and monitoring). Status of its own products: shipping in part.
- [Cisco](vendors/cisco.md): Cisco IQ (Cisco IQ (Quantum Safe Infrastructure assessments)) and Cisco IQ (Cisco IQ (device cryptographic bill of materials, CBOM)). Status of its own products: shipping in part.
- [Cloudflare](vendors/cloudflare.md): Cloudflare analytics (PQ key exchange visibility (HTTP Traffic Analytics, Log Explorer, Logpush)). Status of its own products: shipping in part.
- [Dell](vendors/dell.md): Dell services (Dell Post-Quantum Readiness Assessment). Status of its own products: shipping in part.
- [DigiCert](vendors/digicert.md): DigiCert Trust Lifecycle Manager (Trust Lifecycle Manager, PQC certificate discovery) and DigiCert Quantum Central (Quantum Central (DigiCert ONE)). Status of its own products: shipping in part.
- [Elisity](vendors/elisity.md): Quantum Posture (Elisity Quantum Posture (planned module); cloud service). Status of its own products: shipping in part.
- [ExtraHop](vendors/extrahop.md): RevealX 360 (SaaS NDR) and RevealX Enterprise (self-managed) (Platform (all sensors)) and RevealX 360 (SaaS NDR) and RevealX Enterprise (self-managed) (Platform (all sensors); built-in PQC Readiness dashboard). Status of its own products: shipping in part.
- [F5](vendors/f5.md): F5 Insight for ADSP. Status of its own products: shipping in part.
- [FireMon](vendors/firemon.md): Asset Manager (formerly Lumeta) (Asset Manager Command Center and Scouts; n/a (software or virtual appliance; no FireMon-branded hardware part numbers found)). Status of its own products: shipping in part.
- [Fortanix](vendors/fortanix.md): Key Insight (Fortanix Armor platform) (Key Insight PQC Central; SaaS (EU and North America regions)). Status of its own products: shipping in part.
- [Fortinet](vendors/fortinet.md): FortiManager (FortiManager and FortiNDR (cryptographic inventory)). Status of its own products: shipping in part.
- [Fujitsu](vendors/fujitsu.md): Fujitsu consulting and managed services (ANZ) (Fujitsu and DigiCert certificate lifecycle and post-quantum readiness offering). Status of its own products: shipping in part.
- [Gigamon](vendors/gigamon.md): GigaSMART / GigaVUE Deep Observability Pipeline PQC detection (GigaSMART (models not named on page)), GigaVUE Deep Observability Pipeline PQC readiness (network telemetry) (Deep Observability Pipeline; GigaVUE 6.12) and GigaVUE Application Metadata Intelligence (AMI) (GigaVUE 6.12 (AMI)). Status of its own products: shipping in part.
- [Google Cloud](vendors/google-cloud.md): Cloud KMS (Asymmetric PQC insights dashboard). Status of its own products: shipping in part.
- [HashiCorp Vault](vendors/hashicorp-vault.md): Vault Enterprise Transit secrets engine (Vault Enterprise 2.2.0 and later (key algorithm change)). Status of its own products: shipping in part.
- [IBM](vendors/ibm.md): IBM Z / LinuxONE: crypto discovery (IBM Z Crypto Discovery and Inventory (zCDI); z/OS on z16, z17), IBM Power: crypto discovery (IBM PowerSC 2.3 (AIX, IBM i, Linux endpoints); Power), IBM Quantum Safe / Guardium Cryptography Manager (IBM Quantum Safe Cryptography Manager (Guardium Cryptography Manager 1.0.0 docs)) and IBM Quantum Safe / Guardium Cryptography Manager (IBM Quantum Safe Explorer). Status of its own products: shipping in part.
- [Island](vendors/island.md): Island Digital Experience (DEX) / traffic visibility. Status of its own products: shipping in part.
- [Keyfactor](vendors/keyfactor.md): Keyfactor Command (certificate lifecycle management) (Keyfactor Command 24.4 and later), Bouncy Castle Java (non-FIPS) (Release 1.87), Keyfactor AgileSec (crypto discovery and inventory) (AgileSec on-prem (self-hosted) and SaaS), Keyfactor AgileSec (crypto discovery and inventory) (AgileSec 3.6 and 3.6.1 (on-prem)) and Keyfactor AgileSec (crypto discovery and inventory) (AgileSec with Keyfactor Command integration). Status of its own products: shipping in part.
- [Microsoft](vendors/microsoft.md): Microsoft Defender (Defender for Endpoint (MDE) agent) and Microsoft Defender (Defender Vulnerability Management (MDVM)). Status of its own products: shipping in part.
- [OpenJDK](vendors/openjdk.md): OpenJDK (JDK upstream project) (JDK 26 and later). Status of its own products: shipping in part.
- [Palo Alto Networks](vendors/palo-alto-networks.md): Prisma Access and Quantum-Safe Security (Strata Cloud Manager). Status of its own products: shipping in part.
- [Qualys](vendors/qualys.md): Qualys Certificate View (Enterprise TruRisk Platform, cloud service) (Certificate View; SaaS (no hardware)), Qualys Certificate View (Enterprise TruRisk Platform, cloud service) (Certificate View: KEM algorithm list and cipher-suite PQC flag; SaaS (no hardware)) and Qualys Certificate View (Enterprise TruRisk Platform, cloud service) (Certificate View: PQC Asset Readiness dashboard widget; SaaS (no hardware)). Status of its own products: shipping in part.
- [Red Hat](vendors/red-hat.md): Red Hat Lightspeed (Red Hat Lightspeed cryptographic discovery and CBOMs). Status of its own products: shipping in part.
- [Tanium](vendors/tanium.md): Tanium Certificate Manager (Tanium Certificate Manager (Overview page, post-quantum readiness panel; Atlas)) and Tanium Certificate Manager (Tanium Certificate Manager (inventory of certificates and ciphers)). Status of its own products: shipping in part.
- [Wiz](vendors/wiz.md): Wiz Cloud (CNAPP) (Wiz for PQC Readiness: cryptographic inventory; SaaS), Wiz Cloud (CNAPP) (PQC Readiness Framework and PQC Lens; SaaS), Wiz Cloud (CNAPP) (Cloud services cryptographic bill of materials (CBOM); SaaS), Wiz Code (Wiz Code (SAST/IaC) PQC inventory input; SaaS), Wiz CLI and IDE extension (Wiz CLI (wizcli) CI/CD guardrails; Wiz IDE Extension; SaaS), Wiz Sensor and agents/connectors (Wiz Runtime Sensor; SaaS) and 1 more. Status of its own products: shipping in part.
- [Sectigo](vendors/sectigo.md): Sectigo Quantum Ready (QSPM) (Sectigo Quantum Ready early access (cryptographic discovery and CBOM); n/a (hosted service)). Status of its own products: planned or in preview.
- [Trend Micro](vendors/trend-micro.md): TrendAI Vision One Network Security (TippingPoint) (TippingPoint TPS devices reporting to Vision One Network Overview). Status of its own products: planned or in preview.
- [Zscaler](vendors/zscaler.md): Zscaler Internet Access (ZIA) (ZIA PQC Visibility report and Web Insights PQC log fields). Status of its own products: planned or in preview.
- [Axonius](vendors/axonius.md): Axonius Asset Cloud (Cyber Asset Management) (Cryptographic exposure use case (PQC Exposure Management)), Axonius Asset Cloud (Cyber Asset Management) (Passive network key-exchange analysis and AD/Kerberos mapping) and Axonius Asset Cloud (Cyber Asset Management) (PQC Readiness Virtual Worker (AI Workforce)). Status of its own products: detection tooling only.
- [CrowdStrike](vendors/crowdstrike.md): Falcon for IT (Falcon sensor-based endpoint visibility), Marketplace partner: SandboxAQ AQtive Guard for Falcon (Third-party sensor deployed via Falcon), Marketplace partner: Keyfactor AgileSec (Third-party sensor deployed via Falcon), Marketplace partner: Keyfactor AgileSec (Fusion SOAR integration brief), Marketplace partner: QIZ-1 (QIZ Security) (Cryptographic posture management) and Partner integration: Encryption Consulting CBOM Secure (v1.1). Status of its own products: detection tooling only.
- [Cyera](vendors/cyera.md): Cyera Omni DSPM (SaaS platform (no model or part number published); n/a (SaaS)). Status of its own products: detection tooling only.
- [JFrog](vendors/jfrog.md): JFrog Advanced Security (Xray) (CBOM export (CycloneDX)). Status of its own products: detection tooling only.
- [Tenable](vendors/tenable.md): Nessus (Plugin 277653 Remote Services Using Post-Quantum Ciphers; plugin 277650 Remote Services Not Using Post-Quantum Ciphers), Nessus (Plugin 277651 Post-quantum X509 Signature Algorithms), Nessus (Plugin 277652 Target Cipher Inventory), Nessus (Assessment scan setting Collect cryptographic inventory (Scan and Policy Settings, General, Crypto)), Nessus (Cryptographic Inventory scan template), Tenable Security Center (Scan policy template: Cryptographic Inventory) and 6 more. Status of its own products: detection tooling only.
<!-- END GENERATED: detection-tools -->

## Vendors

Post-quantum ready counts a vendor's product rows whose session keys come from ML-KEM. Not post-quantum ready counts rows with classical key exchange, or with a post-quantum key exchange that is not ML-KEM. A blank cell means none.

<!-- BEGIN GENERATED: vendor-table -->
| Vendor | Category | Status | Post-quantum ready | Not post-quantum ready | Can't be upgraded | Data |
|---|---|---|---|---|---|---|
| [Akamai](vendors/akamai.md) | Application delivery, Network security | Shipping in part | 6 | 5 | 4 | [23 rows](data/vendors/akamai.csv) |
| [Apple](vendors/apple.md) | Operating systems | Shipping in part | 2 | 1 | 2 | [10 rows](data/vendors/apple.csv) |
| [AppViewX](vendors/appviewx.md) | Certificates | Shipping in part |  | 1 | 4 | [21 rows](data/vendors/appviewx.csv) |
| [Arista Networks](vendors/arista.md) | Networking | Shipping in part | 3 | 17 | 7 | [25 rows](data/vendors/arista.csv) |
| [AWS](vendors/aws.md) | Cloud, Key management, Certificates | Shipping in part | 20 | 10 | 7 | [45 rows](data/vendors/aws.csv) |
| [Broadcom](vendors/broadcom.md) | Virtualization, Networking | Shipping in part | 4 | 7 | 3 | [22 rows](data/vendors/broadcom.csv) |
| [Cato Networks](vendors/cato-networks.md) | Network security | Shipping in part |  |  | 2 | [14 rows](data/vendors/cato-networks.csv) |
| [Check Point](vendors/check-point.md) | Network security | Shipping in part | 9 | 5 | 7 | [22 rows](data/vendors/check-point.csv) |
| [Ciena](vendors/ciena.md) | Networking | Shipping in part | 2 | 3 |  | [10 rows](data/vendors/ciena.csv) |
| [Cisco](vendors/cisco.md) | Network security, Networking | Shipping in part | 12 | 12 | 4 | [64 rows](data/vendors/cisco.csv) |
| [Citrix](vendors/citrix.md) | Application delivery, Virtualization | Shipping in part | 2 | 16 | 7 | [21 rows](data/vendors/citrix.csv) |
| [Cloudflare](vendors/cloudflare.md) | Application delivery, Network security | Shipping in part | 13 | 3 | 4 | [25 rows](data/vendors/cloudflare.csv) |
| [Cohesity](vendors/cohesity.md) | Backup | Shipping in part |  | 10 | 17 | [45 rows](data/vendors/cohesity.csv) |
| [Commvault](vendors/commvault.md) | Backup | Shipping in part |  | 9 | 6 | [22 rows](data/vendors/commvault.csv) |
| [CyberArk](vendors/cyberark.md) | Identity, Certificates | Shipping in part |  |  | 4 | [20 rows](data/vendors/cyberark.csv) |
| [Delinea](vendors/delinea.md) | Identity | Shipping in part | 1 | 1 | 1 | [15 rows](data/vendors/delinea.csv) |
| [Dell](vendors/dell.md) | Servers, Storage | Shipping in part | 2 | 1 | 4 | [22 rows](data/vendors/dell.csv) |
| [DigiCert](vendors/digicert.md) | Certificates | Shipping in part | 1 |  | 4 | [31 rows](data/vendors/digicert.csv) |
| [Elisity](vendors/elisity.md) | Network security | Shipping in part |  |  |  | [16 rows](data/vendors/elisity.csv) |
| [Entrust](vendors/entrust.md) | Key management, Certificates | Shipping in part | 5 | 4 | 4 | [29 rows](data/vendors/entrust.csv) |
| [Everpure (formerly Pure Storage)](vendors/everpure.md) | Storage | Shipping in part | 1 |  |  | [13 rows](data/vendors/everpure.csv) |
| [ExtraHop](vendors/extrahop.md) | Security operations | Shipping in part |  | 1 |  | [24 rows](data/vendors/extrahop.csv) |
| [F5](vendors/f5.md) | Application delivery | Shipping in part | 14 | 2 | 6 | [50 rows](data/vendors/f5.csv) |
| [FireMon](vendors/firemon.md) | Security tools | Shipping in part |  |  | 2 | [17 rows](data/vendors/firemon.csv) |
| [Forcepoint](vendors/forcepoint.md) | Network security, Data security | Shipping in part |  | 8 | 1 | [19 rows](data/vendors/forcepoint.csv) |
| [Fortanix](vendors/fortanix.md) | Key management | Shipping in part | 3 | 1 |  | [16 rows](data/vendors/fortanix.csv) |
| [Fortinet](vendors/fortinet.md) | Network security | Shipping in part | 17 | 3 | 17 | [63 rows](data/vendors/fortinet.csv) |
| [Fortra](vendors/fortra.md) | Security tools, File transfer | Shipping in part |  | 2 | 6 | [23 rows](data/vendors/fortra.csv) |
| [Fujitsu](vendors/fujitsu.md) | Servers, Storage | Shipping in part | 1 | 2 | 2 | [16 rows](data/vendors/fujitsu.csv) |
| [Futurex](vendors/futurex.md) | Key management | Shipping in part | 2 | 2 |  | [16 rows](data/vendors/futurex.csv) |
| [Gigamon](vendors/gigamon.md) | Networking | Shipping in part | 1 | 9 | 5 | [18 rows](data/vendors/gigamon.csv) |
| [GitLab](vendors/gitlab.md) | Developer tools | Shipping in part | 1 |  | 1 | [14 rows](data/vendors/gitlab.csv) |
| [Google Chrome and Chromium](vendors/chrome-chromium.md) | Libraries and clients | Shipping in part | 6 | 2 | 6 | [19 rows](data/vendors/chrome-chromium.csv) |
| [Google Cloud](vendors/google-cloud.md) | Cloud, Key management | Shipping in part | 11 | 5 | 1 | [26 rows](data/vendors/google-cloud.csv) |
| [HashiCorp Vault](vendors/hashicorp-vault.md) | Key management | Shipping in part | 4 | 2 | 3 | [20 rows](data/vendors/hashicorp-vault.csv) |
| [HP Inc](vendors/hp-inc.md) | PCs and printers | Shipping in part |  |  | 1 | [3 rows](data/vendors/hp-inc.csv) |
| [HPE](vendors/hpe.md) | Servers, Networking, Storage | Shipping in part |  |  | 1 | [13 rows](data/vendors/hpe.csv) |
| [IBM](vendors/ibm.md) | Servers, Storage, Security tools | Shipping in part | 8 | 7 | 7 | [40 rows](data/vendors/ibm.csv) |
| [Imperva](vendors/imperva.md) | Application delivery, Data security | Shipping in part | 5 | 3 | 5 | [30 rows](data/vendors/imperva.csv) |
| [Island](vendors/island.md) | Libraries and clients | Shipping in part |  |  |  | [12 rows](data/vendors/island.csv) |
| [Ivanti](vendors/ivanti.md) | Endpoint management, Network security | Shipping in part | 2 |  | 1 | [18 rows](data/vendors/ivanti.csv) |
| [Juniper Networks](vendors/juniper.md) | Networking, Network security | Shipping in part |  | 44 | 10 | [55 rows](data/vendors/juniper.csv) |
| [Keyfactor](vendors/keyfactor.md) | Certificates | Shipping in part | 3 |  | 6 | [44 rows](data/vendors/keyfactor.csv) |
| [Lenovo](vendors/lenovo.md) | Servers, Storage | Shipping in part | 4 | 6 | 2 | [24 rows](data/vendors/lenovo.csv) |
| [Microsoft](vendors/microsoft.md) | Operating systems, Cloud | Shipping in part | 12 | 9 | 25 | [115 rows](data/vendors/microsoft.csv) |
| [Mozilla Firefox and NSS](vendors/mozilla-firefox-nss.md) | Libraries and clients | Shipping in part | 9 | 5 | 5 | [23 rows](data/vendors/mozilla-firefox-nss.csv) |
| [NetApp](vendors/netapp.md) | Storage | Shipping in part | 2 | 6 | 4 | [23 rows](data/vendors/netapp.csv) |
| [Netwrix](vendors/netwrix.md) | Identity, Data security | Shipping in part |  |  | 3 | [22 rows](data/vendors/netwrix.csv) |
| [Nokia](vendors/nokia.md) | Networking | Shipping in part | 2 | 19 | 4 | [23 rows](data/vendors/nokia.csv) |
| [NVIDIA](vendors/nvidia.md) | Networking, Servers | Shipping in part |  | 2 | 7 | [28 rows](data/vendors/nvidia.csv) |
| [OpenJDK](vendors/openjdk.md) | Libraries and clients | Shipping in part | 5 | 10 | 5 | [25 rows](data/vendors/openjdk.csv) |
| [OpenSSH](vendors/openssh.md) | Libraries and clients | Shipping in part | 4 | 4 | 3 | [15 rows](data/vendors/openssh.csv) |
| [OpenSSL](vendors/openssl.md) | Libraries and clients | Shipping in part | 8 | 8 | 9 | [19 rows](data/vendors/openssl.csv) |
| [Oracle](vendors/oracle.md) | Cloud, Databases, Libraries and clients | Shipping in part | 11 | 11 | 2 | [38 rows](data/vendors/oracle.csv) |
| [Palo Alto Networks](vendors/palo-alto-networks.md) | Network security | Shipping in part | 11 | 3 | 15 | [46 rows](data/vendors/palo-alto-networks.csv) |
| [Qualys](vendors/qualys.md) | Security tools | Shipping in part |  |  | 2 | [15 rows](data/vendors/qualys.csv) |
| [Radware](vendors/radware.md) | Application delivery, Network security | Shipping in part | 5 | 9 |  | [26 rows](data/vendors/radware.csv) |
| [Red Hat](vendors/red-hat.md) | Operating systems | Shipping in part | 16 | 5 | 8 | [67 rows](data/vendors/red-hat.csv) |
| [Sophos](vendors/sophos.md) | Network security, Endpoint security | Shipping in part |  | 7 | 2 | [21 rows](data/vendors/sophos.csv) |
| [Supermicro](vendors/supermicro.md) | Servers | Shipping in part |  |  | 2 | [19 rows](data/vendors/supermicro.csv) |
| [SUSE](vendors/suse.md) | Operating systems | Shipping in part | 5 | 4 | 13 | [40 rows](data/vendors/suse.csv) |
| [Symantec](vendors/symantec-enterprise.md) | Endpoint security, Network security, Email security | Shipping in part | 5 |  | 2 | [37 rows](data/vendors/symantec-enterprise.csv) |
| [Tanium](vendors/tanium.md) | Endpoint management | Shipping in part |  | 3 | 12 | [29 rows](data/vendors/tanium.csv) |
| [Thales](vendors/thales.md) | Key management | Shipping in part | 13 | 4 | 5 | [30 rows](data/vendors/thales.csv) |
| [Utimaco](vendors/utimaco.md) | Key management | Shipping in part | 2 | 5 | 1 | [12 rows](data/vendors/utimaco.csv) |
| [Varonis](vendors/varonis.md) | Data security | Shipping in part |  | 3 | 2 | [11 rows](data/vendors/varonis.csv) |
| [Veeam](vendors/veeam.md) | Backup | Shipping in part | 1 | 4 | 3 | [20 rows](data/vendors/veeam.csv) |
| [Versa Networks](vendors/versa-networks.md) | Network security, Networking | Shipping in part | 4 | 1 | 1 | [14 rows](data/vendors/versa-networks.csv) |
| [Wiz](vendors/wiz.md) | Cloud, Security tools | Shipping in part |  |  |  | [13 rows](data/vendors/wiz.csv) |
| [Arctic Wolf](vendors/arctic-wolf.md) | Security operations | Planned or in preview |  | 1 | 3 | [18 rows](data/vendors/arctic-wolf.csv) |
| [BeyondTrust](vendors/beyondtrust.md) | Identity | Planned or in preview |  | 2 |  | [13 rows](data/vendors/beyondtrust.csv) |
| [Bitdefender](vendors/bitdefender.md) | Endpoint security | Planned or in preview |  |  |  | [10 rows](data/vendors/bitdefender.csv) |
| [Ericsson Cradlepoint](vendors/ericsson-cradlepoint.md) | Networking | Planned or in preview |  |  | 6 | [27 rows](data/vendors/ericsson-cradlepoint.csv) |
| [GlobalSign](vendors/globalsign.md) | Certificates | Planned or in preview |  | 1 |  | [15 rows](data/vendors/globalsign.csv) |
| [Hitachi Vantara](vendors/hitachi-vantara.md) | Storage | Planned or in preview |  |  |  | [15 rows](data/vendors/hitachi-vantara.csv) |
| [Netskope](vendors/netskope.md) | Network security | Planned or in preview | 3 | 2 | 4 | [20 rows](data/vendors/netskope.csv) |
| [Okta](vendors/okta.md) | Identity | Planned or in preview |  | 1 |  | [16 rows](data/vendors/okta.csv) |
| [Opengear](vendors/opengear.md) | Networking | Planned or in preview |  | 10 | 5 | [21 rows](data/vendors/opengear.csv) |
| [Ping Identity](vendors/ping-identity.md) | Identity | Planned or in preview |  |  |  | [15 rows](data/vendors/ping-identity.csv) |
| [Quantum](vendors/quantum.md) | Storage | Planned or in preview |  |  |  | [11 rows](data/vendors/quantum.csv) |
| [Sectigo](vendors/sectigo.md) | Certificates | Planned or in preview |  |  | 2 | [16 rows](data/vendors/sectigo.csv) |
| [Trellix](vendors/trellix.md) | Endpoint security, Security operations | Planned or in preview |  | 7 | 2 | [21 rows](data/vendors/trellix.csv) |
| [Trend Micro](vendors/trend-micro.md) | Endpoint security | Planned or in preview |  |  | 2 | [18 rows](data/vendors/trend-micro.csv) |
| [Zscaler](vendors/zscaler.md) | Network security | Planned or in preview | 1 | 2 | 3 | [20 rows](data/vendors/zscaler.csv) |
| [Axonius](vendors/axonius.md) | Security tools | Detection tooling only |  | 1 |  | [12 rows](data/vendors/axonius.csv) |
| [CrowdStrike](vendors/crowdstrike.md) | Endpoint security | Detection tooling only |  |  |  | [15 rows](data/vendors/crowdstrike.csv) |
| [Cyera](vendors/cyera.md) | Data security | Detection tooling only |  |  |  | [11 rows](data/vendors/cyera.csv) |
| [JFrog](vendors/jfrog.md) | Developer tools | Detection tooling only |  |  | 2 | [18 rows](data/vendors/jfrog.csv) |
| [Tenable](vendors/tenable.md) | Security tools | Detection tooling only |  | 1 | 6 | [27 rows](data/vendors/tenable.csv) |
| [Abnormal AI](vendors/abnormal-ai.md) | Email security | No public position found |  | 1 |  | [13 rows](data/vendors/abnormal-ai.csv) |
| [APCON](vendors/apcon.md) | Networking | No public position found |  | 1 | 9 | [20 rows](data/vendors/apcon.csv) |
| [Arcserve](vendors/arcserve.md) | Backup | No public position found |  | 2 | 2 | [16 rows](data/vendors/arcserve.csv) |
| [Arctera](vendors/arctera.md) | Backup, Data security | No public position found |  | 1 | 7 | [23 rows](data/vendors/arctera.csv) |
| [Armis](vendors/armis.md) | Security tools, OT and IoT security | No public position found |  |  |  | [17 rows](data/vendors/armis.csv) |
| [ArmorText](vendors/armortext.md) | Messaging | No public position found |  | 2 |  | [7 rows](data/vendors/armortext.csv) |
| [AvePoint](vendors/avepoint.md) | Backup, Data security | No public position found |  |  | 4 | [22 rows](data/vendors/avepoint.csv) |
| [Backblaze](vendors/backblaze.md) | Storage, Cloud | No public position found |  | 2 | 2 | [12 rows](data/vendors/backblaze.csv) |
| [Barracuda](vendors/barracuda.md) | Network security, Email security | No public position found |  | 1 | 16 | [38 rows](data/vendors/barracuda.csv) |
| [Cirrus Data Solutions](vendors/cirrus-data.md) | Storage | No public position found |  |  |  | [6 rows](data/vendors/cirrus-data.csv) |
| [Claroty](vendors/claroty.md) | OT and IoT security | No public position found |  |  | 2 | [17 rows](data/vendors/claroty.csv) |
| [Cleo](vendors/cleo.md) | File transfer | No public position found |  | 3 | 1 | [11 rows](data/vendors/cleo.csv) |
| [CTERA](vendors/ctera.md) | Storage | No public position found |  |  | 5 | [19 rows](data/vendors/ctera.csv) |
| [Dragos](vendors/dragos.md) | OT and IoT security | No public position found |  |  |  | [8 rows](data/vendors/dragos.csv) |
| [Druva](vendors/druva.md) | Backup | No public position found |  | 1 | 5 | [19 rows](data/vendors/druva.csv) |
| [Endor Labs](vendors/endor-labs.md) | Developer tools, Security tools | No public position found |  |  |  | [10 rows](data/vendors/endor-labs.csv) |
| [Extreme Networks](vendors/extreme-networks.md) | Networking | No public position found |  | 3 | 14 | [40 rows](data/vendors/extreme-networks.csv) |
| [Highway 9 Networks](vendors/highway9.md) | Networking | No public position found |  | 2 |  | [7 rows](data/vendors/highway9.csv) |
| [Horizon3.ai](vendors/horizon3-ai.md) | Security tools | No public position found |  | 1 |  | [10 rows](data/vendors/horizon3-ai.csv) |
| [HYCU](vendors/hycu.md) | Backup | No public position found |  | 2 | 1 | [13 rows](data/vendors/hycu.csv) |
| [Illumio](vendors/illumio.md) | Network security | No public position found |  | 1 |  | [14 rows](data/vendors/illumio.csv) |
| [Imprivata](vendors/imprivata.md) | Identity | No public position found |  |  | 2 | [21 rows](data/vendors/imprivata.csv) |
| [Infoblox](vendors/infoblox.md) | DNS and network services | No public position found |  |  | 6 | [32 rows](data/vendors/infoblox.csv) |
| [Jamf](vendors/jamf.md) | Endpoint management | No public position found |  | 1 | 1 | [14 rows](data/vendors/jamf.csv) |
| [Keepit](vendors/keepit.md) | Backup | No public position found |  |  |  | [14 rows](data/vendors/keepit.csv) |
| [KnowBe4](vendors/knowbe4.md) | Security awareness | No public position found |  |  |  | [13 rows](data/vendors/knowbe4.csv) |
| [Nasuni](vendors/nasuni.md) | Storage | No public position found |  |  | 2 | [12 rows](data/vendors/nasuni.csv) |
| [Nile](vendors/nile.md) | Networking | No public position found |  | 5 |  | [9 rows](data/vendors/nile.csv) |
| [Nutanix](vendors/nutanix.md) | Virtualization | No public position found |  | 1 |  | [20 rows](data/vendors/nutanix.csv) |
| [Omnissa](vendors/omnissa.md) | Virtualization, Endpoint management | No public position found |  | 1 | 7 | [29 rows](data/vendors/omnissa.csv) |
| [Panzura](vendors/panzura.md) | Storage | No public position found |  |  |  | [7 rows](data/vendors/panzura.csv) |
| [Proofpoint](vendors/proofpoint.md) | Email security, Data security | No public position found |  | 1 | 3 | [20 rows](data/vendors/proofpoint.csv) |
| [Quest Software](vendors/quest-software.md) | Backup, Identity | No public position found |  |  | 10 | [24 rows](data/vendors/quest-software.csv) |
| [Rubrik](vendors/rubrik.md) | Backup | No public position found |  | 2 | 2 | [18 rows](data/vendors/rubrik.csv) |
| [Ruckus Networks](vendors/ruckus.md) | Networking | No public position found |  | 15 | 7 | [21 rows](data/vendors/ruckus.csv) |
| [Securitas Healthcare](vendors/securitas-healthcare.md) | Healthcare technology | No public position found |  |  | 3 | [22 rows](data/vendors/securitas-healthcare.csv) |
| [Semperis](vendors/semperis.md) | Identity | No public position found |  |  |  | [14 rows](data/vendors/semperis.csv) |
| [SentinelOne](vendors/sentinelone.md) | Endpoint security | No public position found |  | 1 |  | [13 rows](data/vendors/sentinelone.csv) |
| [Silverfort](vendors/silverfort.md) | Identity | No public position found |  |  |  | [11 rows](data/vendors/silverfort.csv) |
| [Snyk](vendors/snyk.md) | Developer tools, Security tools | No public position found |  |  | 1 | [15 rows](data/vendors/snyk.csv) |
| [SonicWall](vendors/sonicwall.md) | Network security | No public position found |  | 6 | 5 | [26 rows](data/vendors/sonicwall.csv) |
| [Sublime Security](vendors/sublime-security.md) | Email security | No public position found |  |  | 1 | [10 rows](data/vendors/sublime-security.csv) |
| [Synology](vendors/synology.md) | Storage | No public position found |  | 5 | 6 | [26 rows](data/vendors/synology.csv) |
| [Tines](vendors/tines.md) | Security operations | No public position found |  |  |  | [16 rows](data/vendors/tines.csv) |
| [Tintri](vendors/tintri.md) | Storage | No public position found |  | 2 | 3 | [14 rows](data/vendors/tintri.csv) |
| [TXOne Networks](vendors/txone-networks.md) | OT and IoT security | No public position found |  |  | 4 | [14 rows](data/vendors/txone-networks.csv) |
| [Verkada](vendors/verkada.md) | Physical security | No public position found |  |  |  | [34 rows](data/vendors/verkada.csv) |
| [Wasabi](vendors/wasabi.md) | Storage, Cloud | No public position found |  |  | 1 | [12 rows](data/vendors/wasabi.csv) |
| [WatchGuard](vendors/watchguard.md) | Network security | No public position found |  | 1 | 7 | [25 rows](data/vendors/watchguard.csv) |
| [Zero Networks](vendors/zero-networks.md) | Network security | No public position found |  | 1 |  | [10 rows](data/vendors/zero-networks.csv) |
| [Zerto](vendors/zerto-hpe.md) | Backup | No public position found |  |  | 5 | [19 rows](data/vendors/zerto-hpe.csv) |
<!-- END GENERATED: vendor-table -->

## How this list was built

Each row covers one product, model or version, and feature. The sources are the vendor's public documentation, release notes, datasheets, FIPS certificates and end-of-life notices; where a row relies on trade press or another third party, its source type says so. Sources behind a login are recorded with the URL of the login page and were never opened with an account. A model is marked not supported only when the vendor says so, when its supported-models list for the PQC release leaves the model out, or when its end-of-support notice covers a version older than the PQC release. Anything inferred is marked none found, with the reasoning in the row's notes. Each vendor page shows when its sources were last checked.

<!-- BEGIN GENERATED: how-built -->
Across the 578 generally available PQC product rows (detection tooling left out):

- On by default or opt-in: on by default 142, opt-in 253, not applicable 52, not stated 131.
- In FIPS mode: works in FIPS mode 42, off in FIPS mode 50, waiting on FIPS validation 26, not stated 460.
- Algorithm family: lattice 394, hash-based 33, code-based 1, mixed 56, not applicable 26, not stated 68.
- Hybrid with a classical algorithm: yes 296, PQC only 160, not stated 122.
- How installed gear gets it: turn on a setting 79, software update 379, firmware update 50, new hardware needed 12, end of life 7, none announced 13, not stated 38.
- Whether a later update can change the algorithm: by update 499, new hardware needed 15, not stated 64.
- Where the PQC runs: hardware 64, software 319, not stated 195.

Claim checks, where a vendor's wording and its documentation differ: 401 rows from 86 vendors.

Key exchange across all 3042 product rows, including rows with no PQC feature:

- Post-quantum ready: 284
- Classical only: 391
- Post-quantum, not ML-KEM: 28
- Not applicable: 744
- Not stated: 1595
<!-- END GENERATED: how-built -->

The field rules are in [docs/SCHEMA.md](docs/SCHEMA.md). [docs/COLLECTING.md](docs/COLLECTING.md) is the recipe for adding or refreshing a vendor.

## Files

| File | What it holds |
|---|---|
| [vendors.csv](vendors.csv) | One summary line per vendor. GitHub shows it as a searchable table. |
| [products.csv](products.csv) | Every product row from every vendor in one file. |
| [vendors/](vendors/) | One page per vendor, with every row and its source. |
| [GAPS.md](GAPS.md) | The open questions for each vendor, short enough to paste into a message. |
| [data/vendors/](data/vendors/) | The source data: one CSV per vendor. Everything above is generated from it. |
| [docs/](docs/) | The guides above, the field rules and the recipe for collecting a vendor. |
| [templates/inventory-template.csv](templates/inventory-template.csv) | The inventory template for the matcher. |
| [tools/](tools/) | `build.py` validates the data and regenerates the files above; `match_inventory.py` checks an inventory. |

## Terms

- ML-KEM (FIPS 203): the NIST standard key-encapsulation mechanism, used to agree on a shared key in a quantum-resistant way. Previously called Kyber.
- ML-DSA (FIPS 204): the NIST standard for quantum-resistant digital signatures, previously called Dilithium.
- SLH-DSA (FIPS 205): a hash-based signature standard, previously called SPHINCS+.
- LMS: Leighton-Micali Signatures (NIST SP 800-208), a stateful hash-based signature scheme. The signer has to track state, so it is used mainly for firmware and code signing.
- Hybrid key exchange: a classical algorithm such as X25519 combined with ML-KEM, so the session stays protected if either one holds. X25519MLKEM768 is the common hybrid for TLS 1.3.
- Pre-standard Kyber: versions of Kyber from before the ML-KEM standard, such as the X25519Kyber768Draft00 group. They do not interoperate with ML-KEM.
- sntrup761x25519: a hybrid of NTRU Prime and X25519 for SSH. It is post-quantum but not a NIST standard. OpenSSH used it by default from 9.0 until 10.0 switched to ML-KEM.
- CNSA 2.0: the NSA's Commercial National Security Algorithm Suite 2.0, the algorithm set required for National Security Systems.
- FIPS mode: a product setting that restricts it to approved algorithms inside a FIPS 140-validated cryptographic module.
- Claim check: a sentence on a row where the vendor's wording and its documentation differ, citing both.

## Contributing and license

Corrections and new detail are welcome from anyone, including vendors and partners. If a row is out of date, open an issue with a link to the vendor's source; [CONTRIBUTING.md](CONTRIBUTING.md) covers the rest.

Maintained by Edge Solutions. Data and documentation are licensed under CC BY 4.0, and the scripts under the MIT License; see [LICENSE](LICENSE).
