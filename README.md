# Hardware and encryption readiness for post-quantum cryptography

This repository tracks which IT vendors support post-quantum cryptography (PQC) in products you can buy today: firewalls, servers, storage, backup software, endpoint tools and the operating systems they run on. For each vendor it lists what is available, what has to be true before you can use it, and where we found it.

It covers 37 vendors. Every row, with its source link, is in [vendors.csv](vendors.csv), which GitHub shows as a searchable table.

## Why now

On December 2, 2026, the NSA told owners and vendors of National Security Systems to speed up their move to PQC. The same day, NSA, CISA and the Office of the National Cyber Director said in a joint statement that recent advances do not pose an immediate or widespread threat to today's encryption ([Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)).

For most IT teams the useful question is narrower: which of the gear already in the rack can use the new algorithms, and what has to change first.

## What we found

| Status | Vendors |
|---|---|
| Shipping in part | 16 |
| Plans or tooling only | 4 |
| No public position found | 17 |

"Shipping in part" means at least one generally available product has a PQC feature. Coverage inside a vendor's product line is uneven, so check the specific product. "No public position found" means we searched and found nothing; it does not mean the vendor has no plan.

These patterns repeat across vendors:

1. PQC and FIPS mode often cannot run together. NetApp ONTAP, Veeam and NetBackup document this. Red Hat's PQC algorithms are not yet in its validated FIPS provider, and Broadcom will not enable PQC in ESXi, vCenter or NSX until FIPS-certified implementations exist. If you run FIPS mode for compliance, plan for that gap.
2. Quantum-resistant firmware signing comes with new hardware: HPE ProLiant Gen12, Dell PowerEdge systems shipping from 2026, and HP business PCs. Check which models in your fleet are covered.
3. Most features are opt-in. RHEL 10.1, NGINXaaS, HP business PC firmware checks and Apple's OS 26 releases are the exceptions we found that turn it on by default.
4. Some backup products still use pre-standard names (Kyber, Dilithium) instead of the final FIPS 203 and FIPS 204 names. Ask whether an update moves them to the standard.

## Vendors

| Vendor | Category | Status |
|---|---|---|
| Cisco | Network security | Shipping in part |
| Fortinet | Network security | Shipping in part |
| Palo Alto Networks | Network security | Shipping in part |
| F5 | Application delivery | Shipping in part |
| Microsoft | Operating systems and cloud | Shipping in part |
| Red Hat | Operating systems | Shipping in part |
| Broadcom | Virtualization and networking | Shipping in part |
| NetApp | Storage | Shipping in part |
| Veeam | Backup | Shipping in part |
| Commvault | Backup | Shipping in part |
| Cohesity | Backup | Shipping in part |
| Dell | Servers and PCs | Shipping in part |
| HPE | Servers and networking | Shipping in part |
| HP Inc | PCs and printers | Shipping in part |
| Pure Storage | Storage | Shipping in part |
| Tenable | Security tools | Shipping in part |
| Hitachi Vantara | Storage | Plans or tooling only |
| Tanium | Endpoint management | Plans or tooling only |
| Trend Micro | Security tools | Plans or tooling only |
| Quantum | Storage | Plans or tooling only |
| WatchGuard | Network security | No public position found |
| Imprivata | Identity and access | No public position found |
| Nutanix | Virtualization | No public position found |
| Rubrik | Backup | No public position found |
| Infoblox | DNS and network services | No public position found |
| CrowdStrike | Endpoint security | No public position found |
| Barracuda | Network security | No public position found |
| Extreme Networks | Networking | No public position found |
| SentinelOne | Endpoint security | No public position found |
| Abnormal AI | Email security | No public position found |
| KnowBe4 | Security awareness | No public position found |
| Verkada | Physical security | No public position found |
| Securitas Healthcare | Healthcare technology | No public position found |
| Synology | Storage | No public position found |
| Omnissa | Virtual desktops | No public position found |
| Jamf | Device management | No public position found |
| Ericsson Cradlepoint | Networking | No public position found |

## Terms

- ML-KEM (FIPS 203): the NIST standard for quantum-resistant key exchange, previously called Kyber.
- ML-DSA (FIPS 204): the NIST standard for quantum-resistant digital signatures, previously called Dilithium.
- SLH-DSA (FIPS 205): a hash-based signature standard, previously called SPHINCS+.
- LMS: Leighton-Micali Signatures (NIST SP 800-208), a hash-based signature scheme used to sign firmware.
- Hybrid key exchange: a classical algorithm such as X25519 combined with ML-KEM, so the session stays protected if either one holds. X25519MLKEM768 is the common hybrid for TLS 1.3.
- FIPS mode: a product setting that limits it to FIPS 140-validated cryptography.

## Using this list

Vendors add PQC features with most releases. Check the linked source before you rely on a row, and confirm the version with the vendor before you plan a purchase or a change. Rows marked "Search summary," "Trade press" or "Web search" in the Checked against column were not confirmed against the vendor's own documentation.

Maintained by Edge Solutions. If a row is out of date, open an issue with a link to the vendor's source.
