# Hardware and encryption readiness for post-quantum cryptography

This repository tracks which IT vendors support post-quantum cryptography (PQC) in products you can buy today: firewalls, servers, storage, backup software, endpoint tools and the operating systems they run on. For each vendor it lists what is available, what has to be true before you can use it, and where we found it.

It covers 37 vendors. The full detail for each, with a source link where we have one, is in [vendors.csv](vendors.csv), which GitHub shows as a searchable table.

## Why now

On December 2, 2026, the NSA told owners and vendors of National Security Systems to speed up their move to PQC, citing rapid advances in AI. The same day, NSA, CISA and the Office of the National Cyber Director said in a joint statement that those advances "do not present an immediate and widespread threat" to current cryptography ([Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)).

For most IT teams the useful question is narrower: which of the gear already in the rack can use the new algorithms, and what has to change first.

## What we found

| Status | Vendors |
|---|---|
| Shipping in part | 15 |
| Plans or tooling only | 6 |
| No public position found | 16 |

"Shipping in part" means at least one generally available product has a PQC feature. Coverage inside a vendor's product line is uneven, so check the specific product. "Plans or tooling only" means the vendor has published a plan or statement, or sells tooling that finds PQC gaps, but we found no PQC in its own shipping products. "No public position found" means we searched and found nothing; it does not mean the vendor has no plan.

These patterns repeat across vendors:

1. PQC and FIPS mode often cannot run together. NetApp ONTAP, Veeam and NetBackup document this. Red Hat's PQC algorithms are not yet in its validated FIPS provider, and Broadcom will not enable PQC in ESXi, vCenter or NSX until FIPS-certified implementations exist. If you run FIPS mode for compliance, plan for that gap.
2. Quantum-resistant firmware signing comes with new hardware: HPE ProLiant Gen12, Dell PowerEdge systems shipping from 2026, and HP business PCs. Check which models in your fleet are covered.
3. Most features are opt-in. RHEL 10.1, NGINXaaS, HP business PC firmware checks and Apple's OS 26 releases are the exceptions we found that turn it on by default.
4. Some backup products still use pre-standard versions of the algorithms (Kyber, Dilithium), which do not interoperate with the final ML-KEM and ML-DSA standards. Ask whether an update moves them to the standard.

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
| Everpure (formerly Pure Storage) | Storage | Shipping in part |
| Tenable | Security tools | Plans or tooling only |
| Hitachi Vantara | Storage | Plans or tooling only |
| Tanium | Endpoint management | Plans or tooling only |
| Trend Micro | Security tools | Plans or tooling only |
| Quantum | Storage | Plans or tooling only |
| CrowdStrike | Endpoint security | Plans or tooling only |
| WatchGuard | Network security | No public position found |
| Imprivata | Identity and access | No public position found |
| Nutanix | Virtualization | No public position found |
| Rubrik | Backup | No public position found |
| Infoblox | DNS and network services | No public position found |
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

- ML-KEM (FIPS 203): the NIST standard key-encapsulation mechanism, used to agree on a shared key in a quantum-resistant way. Previously called Kyber.
- ML-DSA (FIPS 204): the NIST standard for quantum-resistant digital signatures, previously called Dilithium.
- SLH-DSA (FIPS 205): a hash-based signature standard, previously called SPHINCS+.
- LMS: Leighton-Micali Signatures (NIST SP 800-208), a stateful hash-based signature scheme. The signer has to track state, so it is used mainly for firmware and code signing.
- Hybrid key exchange: a classical algorithm such as X25519 combined with ML-KEM, so the session stays protected if either one holds. X25519MLKEM768 is the common hybrid for TLS 1.3.
- FIPS mode: a product setting that restricts it to approved algorithms inside a FIPS 140-validated cryptographic module.

## Using this list

Vendors add PQC features with most releases. Check the linked source before you rely on a row, and confirm the version with the vendor before you plan a purchase or a change.

The Checked against column says how far each row was confirmed: Vendor docs, Vendor blog or statement, Trade press, Search summary, or Web search only. Rows marked Trade press, Search summary or Web search only were not confirmed against the vendor's own documentation.

Maintained by Edge Solutions. If a row is out of date, open an issue with a link to the vendor's source.
