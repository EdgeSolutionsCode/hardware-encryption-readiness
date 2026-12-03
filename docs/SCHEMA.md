# Data format

Each vendor has one CSV file, `data/vendors/<slug>.csv`. A row covers one product line, model, series or version for one feature area, such as TLS, SSH or firmware signing. `data/registry.csv` lists the vendors.

Everything else is generated from those files by `python3 tools/build.py build`. Do not edit generated files by hand; the next build overwrites them.

| File | Holds | Written by |
|---|---|---|
| `data/registry.csv` | One line per vendor: slug, name, category, domains, scope | Hand |
| `data/vendors/<slug>.csv` | The vendor's product rows | Hand, or `tools/build.py import` |
| `vendors.csv` | One summary line per vendor | Build |
| `products.csv` | Every product row from every vendor, with its category | Build |
| `vendors/<slug>.md` | One page per vendor | Build |
| `GAPS.md` | Open questions for each vendor | Build |
| `README.md` | The blocks between `GENERATED` markers | Build |
| This file | The vocabulary tables at the end | Build |

## data/registry.csv

| Column | What goes in it |
|---|---|
| `slug` | Lowercase letters, digits and hyphens. It names the vendor file and page. |
| `vendor` | The vendor's name as it should appear everywhere. Every row in the vendor file repeats it exactly. |
| `category` | One to three categories from the table at the end, separated by `; `. |
| `domains` | The vendor's web domains, separated by `; `. Sources on these domains count as the vendor's own. |
| `scope` | One or two sentences on what the file covers when that is not obvious, such as "Data-center products only." |

## Vendor file columns

The header is these 29 columns in this order. The first 27 are the collector format described in [COLLECTING.md](COLLECTING.md); `pqc_algorithms` and `partner_confirmed` are filled in the repository.

| Column | What goes in it |
|---|---|
| `vendor` | The name from `data/registry.csv`. |
| `product_line` | Required. The product family as the vendor names it. |
| `model_or_series` | The models, series or versions the row covers. Name them; a reader matches their own gear against this column. |
| `part_number` | Part numbers or SKUs, when the source lists them. |
| `hardware_generation` | A generation or hardware revision, such as Gen12 or Rev. B. |
| `min_version` | The first version or release that has the feature, such as `IOS XE 26.1.1`. At most 80 characters. Explanations and where the version came from go in `notes`. |
| `feature_area` | Where the PQC applies. Vocabulary below. |
| `algorithms` | The algorithms in the vendor's own words, as written in the source. |
| `default_state` | On by default or opt-in. |
| `fips_interaction` | What happens to the feature in FIPS mode. |
| `availability` | Generally available, preview, announced, not supported or none found. |
| `announced_date` | `YYYY-MM-DD` of the announcement or release. On an announced row, the target date or release if the vendor gave one. |
| `source_url` | One `http` or `https` link. For a source behind a login, the URL of the login or request page. |
| `source_access` | Who can read the source. Gated sources are recorded, never opened with an account. |
| `checked_date` | `YYYY-MM-DD` when the source was last read. |
| `notes` | Facts that do not fit elsewhere: limits, quotes, where a version came from. A not-supported row starts with its basis (below). |
| `algorithm_family` | Lattice, hash-based, code-based or mixed. Must agree with `pqc_algorithms`. |
| `hybrid` | Whether the PQC runs in a hybrid with a classical algorithm. |
| `crypto_agility` | Whether a later software or firmware update can change the algorithm. |
| `customer_action` | Required. What a customer should do, in one or two sentences. |
| `source_type` | Vendor docs, vendor announcement or third party. Empty only when there is no source. |
| `announcement_url` | The vendor's announcement, when it is not the source. |
| `kb_url` | A knowledge-base article, admin guide or how-to page for the feature. |
| `upgrade_path` | How installed gear gets the feature. |
| `pqc_key_exchange` | Whether session keys come from ML-KEM. This drives the "post-quantum ready" counts. |
| `implementation` | Whether the PQC runs in hardware or software. Put any published performance figure in `notes`. |
| `claim_check` | One sentence on one line, only where the vendor's wording and its documentation differ, such as a "quantum-safe" label on a product that uses classical key exchange. State what each page says and cite the pages in the URL columns. Leave it empty otherwise. |
| `pqc_algorithms` | Standard names from the table at the end, separated by `; `. Import fills it from `algorithms`; check it by hand. |
| `partner_confirmed` | Set when a vendor or partner confirms a fact in a public issue: `Organization; role; YYYY-MM-DD; https://github.com/<owner>/<repo>/issues/N`. Organizations and roles only, never personal names. |

## Rules the validator checks

`python3 tools/build.py validate` checks every file against these rules.

- Every vocabulary column holds one of the values listed at the end of this file.
- A row with no PQC feature (none found, not supported, or detection tooling) writes `n/a` in `algorithm_family`, `hybrid`, `crypto_agility`, `fips_interaction` and `implementation`, and lists no `pqc_algorithms`. A row with a feature writes `unknown`, not `n/a`, when the sources do not say.
- A not-supported row is gear or a platform that cannot run the release that carries PQC. Its `notes` start with one of two sentences, "Basis: the vendor states it." or "Basis: the vendor's end-of-life or end-of-sale notice.", and its `upgrade_path` is `replace-hardware` or `end-of-life`. An older version on gear that can update in place is `none-found` with `upgrade_path` `software-update`. A row inferred from absence, such as a model missing from a compatibility list or a blank table cell, is `none-found`, with a note saying so.
- `pqc_key_exchange` is `yes` only when `pqc_algorithms` names ML-KEM, alone or in a hybrid. A row whose post-quantum key exchange is a draft Kyber group or another KEM, such as sntrup761x25519, is `non-standard-pqc`, and its `customer_action` says the key exchange is not ML-KEM. A generally available or preview row that names ML-KEM is never `no`.
- A hybrid name in `pqc_algorithms`, such as `X25519MLKEM768`, means `hybrid` is `yes`.
- A generally available, preview, announced or not-supported row needs a public source, unless a vendor or partner confirmed it in a public issue (`partner_confirmed`).
- `claim_check` is one line and needs a link on the row.
- `upgrade_path` is `enable-setting` only for a released feature.
- Dates are `YYYY-MM-DD`, from January 1, 2024 through today.
- No prices, no confidentiality markings, and no deal or partner-program details in any column.
- The file is in canonical CSV form. `python3 tools/build.py fmt` rewrites it that way.

## How the summaries count

- **Vendor status** comes from the rows. Shipping in part: at least one generally available PQC feature, not counting detection tooling. Planned or in preview: no generally available feature, but a preview or an announcement. Detection tooling only: tools that find classical cryptography, with no PQC in the vendor's own products. No public position found: none of these.
- **Post-quantum ready** counts rows with `pqc_key_exchange` `yes`. **Not post-quantum ready** counts rows with `no` or `non-standard-pqc`: classical key exchange, or a post-quantum key exchange that is not ML-KEM.
- **Can't be upgraded** counts not-supported rows plus rows whose `upgrade_path` is `replace-hardware` or `end-of-life`, leaving out a release that already has a PQC feature and is only end of life.

## Vocabularies

Generated from `tools/build.py`. To add a value, change it there and run the build.

<!-- BEGIN GENERATED: vocabularies -->
### feature_area

| Value | Shown as | Meaning |
|---|---|---|
| `ipsec-ikev2` | IPsec / IKEv2 | Site-to-site VPN: IKEv2 key exchange and authentication. |
| `tls` | TLS | TLS for services the product offers or proxies: web, API, load balancing, inspection, decryption. |
| `ssh` | SSH | SSH key exchange, host keys or user authentication. |
| `macsec` | MACsec | MACsec key agreement on network links. |
| `vpn-client` | VPN client | Remote-access VPN: the client and the gateway it connects to. |
| `management-plane` | Management plane | The product's own admin access: web UI, API and CLI sessions. |
| `firmware-signing` | Firmware signing | Signatures on firmware, OS images or update packages. |
| `secure-boot` | Secure boot | Signature checks in the boot chain. |
| `root-of-trust` | Root of trust | The hardware or silicon root of trust that anchors those checks. |
| `data-at-rest` | Data at rest | Stored-data encryption and the key exchange or key wrapping around it. AES-256 alone is not PQC. |
| `backup-transport` | Backup transport | Backup data moving between backup components. |
| `crypto-inventory` | Crypto inventory | Tooling that finds where classical cryptography is in use. Adds no PQC protection and does not count toward Shipping in part. |
| `other` | Other | A PQC feature outside these areas, such as cryptographic libraries or Fibre Channel encryption. Say what it is in notes. |

### default_state

| Value | Shown as | Meaning |
|---|---|---|
| `on` | On by default | Works after install or upgrade with no configuration. |
| `opt-in` | Opt-in | Has to be enabled or configured. |
| `n/a` | Not applicable | Nothing to switch on, or no PQC feature on this row. |
| `unknown` | Unknown | The sources do not say. |

### fips_interaction

| Value | Shown as | Meaning |
|---|---|---|
| `compatible` | Works in FIPS mode | The vendor says the feature works with FIPS mode on. |
| `not-in-fips-mode` | Off in FIPS mode | FIPS mode turns the feature off or blocks it. |
| `pending-validation` | Waiting on FIPS validation | The PQC code is outside the validated module, or the vendor holds it back until a validated version exists. |
| `n/a` | Not applicable | No PQC feature on the row: nothing found, not supported, detection tooling, or only a mechanism such as preshared keys. |
| `unknown` | Unknown | The sources do not say. |

### availability

| Value | Shown as | Meaning |
|---|---|---|
| `ga` | Generally available | In a released, supported version. |
| `preview` | Preview | In a beta, preview, early-access or tech-preview release. |
| `announced` | Announced | A public statement of plans only. Put the date or target release in announced_date. |
| `not-supported` | Not supported | Gear or a platform that cannot run the release that carries PQC, per the vendor's own statement or its end-of-life or end-of-sale notice. Name the models and cite the source. An older version that can update in place is none-found, and so is anything inferred from absence. |
| `none-found` | None found | Searched and found nothing public. This does not mean the vendor has no plan. |

### source_access

| Value | Shown as | Meaning |
|---|---|---|
| `public` | Public | Anyone can read it without signing in. |
| `free-login` | Free account login | Needs a free account anyone can create. |
| `partner-portal` | Partner portal | Needs a reseller or partner login. |
| `customer-portal` | Customer support portal | Needs a customer or support-contract login. |
| `nda` | NDA | The vendor shares it only under a non-disclosure agreement. |
| `sales-contact` | Sales contact only | The vendor says to ask sales or the account team. |
| `none-found` | None found | No source found; source_url is empty. |

### algorithm_family

| Value | Shown as | Meaning |
|---|---|---|
| `lattice` | Lattice | ML-KEM, ML-DSA, FN-DSA and pre-standard Kyber, Dilithium, Falcon. |
| `hash-based` | Hash-based | SLH-DSA, LMS, XMSS. |
| `code-based` | Code-based | HQC and other code-based KEMs. |
| `mixed` | Mixed | More than one family on the row. |
| `n/a` | Not applicable | No PQC algorithm on the row, or a mechanism such as preshared keys. |
| `unknown` | Unknown | The sources do not say. |

### hybrid

| Value | Shown as | Meaning |
|---|---|---|
| `yes` | Hybrid | PQC combined with a classical algorithm, such as X25519MLKEM768. |
| `no` | PQC only | PQC with no classical component. |
| `n/a` | Not applicable | No PQC feature on the row. |
| `unknown` | Unknown | The sources do not say. |

### crypto_agility

| Value | Shown as | Meaning |
|---|---|---|
| `field-updatable` | Software or firmware update | The algorithm can change through a software or firmware update. |
| `hardware-bound` | New hardware needed | Changing the algorithm needs new hardware. |
| `n/a` | Not applicable | No PQC feature on the row. |
| `unknown` | Unknown | The sources do not say. |

### source_type

| Value | Shown as | Meaning |
|---|---|---|
| `vendor-docs` | Vendor docs | The vendor's own documentation, release notes, datasheets or support pages. |
| `vendor-announcement` | Vendor announcement | The vendor's blog, press release, news or event material. |
| `third-party` | Third party | Anyone else: trade press, partners, resellers, standards bodies, NIST certificates. |

### upgrade_path

| Value | Shown as | Meaning |
|---|---|---|
| `enable-setting` | Turn on a setting | The installed version has it; a setting or policy turns it on. |
| `software-update` | Software update | A software, OS or service update brings it. |
| `firmware-update` | Firmware update | A firmware update brings it to installed hardware. |
| `replace-hardware` | New hardware needed | Installed hardware will not get it; a newer model or generation is needed. |
| `end-of-life` | End of life | The product or model is end-of-life or end-of-sale and will not get it. An older release of a product that is still supported is not end-of-life. |
| `none-announced` | None announced | The vendor has announced no way to get it. |
| `unknown` | Unknown | The sources do not say. |

### pqc_key_exchange

| Value | Shown as | Meaning |
|---|---|---|
| `yes` | Post-quantum ready | Session keys come from ML-KEM, alone or in a hybrid with a classical algorithm. |
| `no` | Classical only | Session keys come from classical key exchange only, whatever the bulk cipher. AES-256 over classical key exchange is not post-quantum ready. |
| `non-standard-pqc` | Post-quantum, not ML-KEM | A post-quantum key exchange that is not ML-KEM: a draft Kyber group, or a KEM that is not a NIST standard, such as NTRU Prime (sntrup761x25519, OpenSSH's long-standing default). It does not interoperate with ML-KEM peers and does not meet the ML-KEM test. |
| `n/a` | Not applicable | No key exchange on the row, such as firmware signing. |
| `unknown` | Not stated | The sources do not say. |

### implementation

| Value | Shown as | Meaning |
|---|---|---|
| `hardware` | Hardware | PQC runs in dedicated hardware, such as a crypto engine or ASIC. |
| `software` | Software | PQC runs in software on general-purpose CPUs; it can cut throughput. Put published performance figures in notes. |
| `n/a` | Not applicable | No PQC feature on the row. |
| `unknown` | Unknown | The sources do not say. |

### pqc_algorithms

Separate names with `; `. Standing: *standard* is a NIST standard or IETF draft built on one; *pre-standard* is an older draft that does not interoperate with the final standard; *not-nist* is not a NIST standard; *mechanism* is not a PQC algorithm.

| Name | Family | Hybrid | Standing | Meaning |
|---|---|---|---|---|
| `ML-KEM-512` | lattice | no | standard | ML-KEM parameter set 512 (FIPS 203). |
| `ML-KEM-768` | lattice | no | standard | ML-KEM parameter set 768 (FIPS 203). |
| `ML-KEM-1024` | lattice | no | standard | ML-KEM parameter set 1024 (FIPS 203). |
| `ML-KEM` | lattice | no | standard | ML-KEM, parameter set not stated. |
| `X25519MLKEM768` | lattice | yes | standard | Hybrid TLS 1.3 group: X25519 plus ML-KEM-768. |
| `SecP256r1MLKEM768` | lattice | yes | standard | Hybrid TLS 1.3 group: P-256 plus ML-KEM-768. |
| `SecP384r1MLKEM1024` | lattice | yes | standard | Hybrid TLS 1.3 group: P-384 plus ML-KEM-1024. |
| `mlkem768x25519-sha256` | lattice | yes | standard | Hybrid SSH key exchange: ML-KEM-768 plus X25519. |
| `hybrid-ML-KEM` | lattice | yes | standard | Hybrid key exchange with ML-KEM; the exact combination is not named. |
| `composite-ML-KEM` | lattice | yes | standard | Composite ML-KEM (IETF draft): ML-KEM bound to a classical algorithm. |
| `ML-DSA-44` | lattice | no | standard | ML-DSA parameter set 44 (FIPS 204). |
| `ML-DSA-65` | lattice | no | standard | ML-DSA parameter set 65 (FIPS 204). |
| `ML-DSA-87` | lattice | no | standard | ML-DSA parameter set 87 (FIPS 204). |
| `ML-DSA` | lattice | no | standard | ML-DSA, parameter set not stated. |
| `HashML-DSA` | lattice | no | standard | Pre-hash ML-DSA (FIPS 204). |
| `composite-ML-DSA` | lattice | yes | standard | Composite ML-DSA (IETF draft): ML-DSA bound to a classical signature. |
| `FN-DSA` | lattice | no | standard | FN-DSA, the Falcon-based signature standard (FIPS 206). |
| `SLH-DSA` | hash-based | no | standard | SLH-DSA (FIPS 205); name the parameter set in notes. |
| `LMS` | hash-based | no | standard | LMS or HSS (NIST SP 800-208). |
| `XMSS` | hash-based | no | standard | XMSS (NIST SP 800-208). |
| `XMSS^MT` | hash-based | no | standard | XMSS^MT (NIST SP 800-208). |
| `HQC` | code-based | no | standard | HQC, the code-based KEM NIST selected in 2025. |
| `Kyber-512` | lattice | no | pre-standard | Third-round Kyber submission; does not interoperate with ML-KEM. |
| `Kyber-768` | lattice | no | pre-standard | Third-round Kyber submission; does not interoperate with ML-KEM. |
| `Kyber-1024` | lattice | no | pre-standard | Third-round Kyber submission; does not interoperate with ML-KEM. |
| `Kyber` | lattice | no | pre-standard | Kyber, parameter set not stated; does not interoperate with ML-KEM. |
| `X25519Kyber768` | lattice | yes | pre-standard | Draft hybrid TLS group X25519Kyber768Draft00; does not interoperate with X25519MLKEM768. |
| `Dilithium2` | lattice | no | pre-standard | Third-round Dilithium submission; does not interoperate with ML-DSA. |
| `Dilithium3` | lattice | no | pre-standard | Third-round Dilithium submission; does not interoperate with ML-DSA. |
| `Dilithium5` | lattice | no | pre-standard | Third-round Dilithium submission; does not interoperate with ML-DSA. |
| `Dilithium` | lattice | no | pre-standard | Dilithium, parameter set not stated; does not interoperate with ML-DSA. |
| `Falcon` | lattice | no | pre-standard | Third-round Falcon submission; the standard version is FN-DSA. |
| `SPHINCS+` | hash-based | no | pre-standard | Third-round SPHINCS+ submission; does not interoperate with SLH-DSA. |
| `FrodoKEM` | lattice | no | not-nist | FrodoKEM; not a NIST standard. |
| `NTRU-Prime` | lattice | no | not-nist | NTRU Prime (sntrup761); not a NIST standard. |
| `sntrup761x25519-sha512` | lattice | yes | not-nist | Hybrid SSH key exchange: sntrup761 plus X25519. |
| `BIKE` | code-based | no | not-nist | BIKE; not a NIST standard. |
| `Classic-McEliece` | code-based | no | not-nist | Classic McEliece; not a NIST standard. |
| `PPK` | n/a | no | mechanism | Post-quantum preshared keys for IKEv2 (RFC 8784); symmetric, no PQC algorithm. |
| `QKD` | n/a | no | mechanism | Quantum key distribution key delivery, such as ETSI GS QKD 014; not a PQC algorithm. |

### category (data/registry.csv)

One to three, separated by `; `.

| Category | Covers |
|---|---|
| Networking | Switches, routers, wireless, optical, SD-WAN and WAN edge. |
| Network security | Firewalls, VPN gateways and secure access. |
| Application delivery | Load balancers, CDNs and web application firewalls. |
| DNS and network services | DNS, DHCP and IP address management. |
| Servers | Server hardware and its management controllers. |
| Storage | Block, file and object storage. |
| Backup | Backup and recovery software, services and appliances. |
| Virtualization | Hypervisors, hyperconverged platforms and virtual desktops. |
| Operating systems | Server and client operating systems. |
| Cloud | Public cloud platforms and cloud services. |
| Endpoint security | Endpoint detection and response, antivirus and workload protection. |
| Endpoint management | Device management and IT operations tools. |
| Security operations | SIEM, managed detection and response, and security testing. |
| Security tools | Vulnerability, exposure and asset management. |
| Data security | Data discovery, classification and protection. |
| Email security | Email filtering and protection. |
| Security awareness | Security training and phishing simulation. |
| Identity | Identity providers, access management and privileged access. |
| Key management | Hardware security modules, key managers and secrets managers. |
| Certificates | Certificate authorities, PKI and certificate lifecycle management. |
| Libraries and clients | Cryptographic libraries, SSH, browsers and language runtimes. |
| OT and IoT security | Industrial, IoT and medical device security. |
| Physical security | Cameras, sensors and access control. |
| Healthcare technology | Clinical and healthcare systems. |
| Messaging | Secure messaging and collaboration. |
| File transfer | Managed file transfer and B2B integration. |
| Developer tools | Source control, CI/CD, artifact repositories and code security scanning. |
| Databases | Database software and services. |
| PCs and printers | Business PCs and printers. |

### Vendor status (derived)

| Status | Rule |
|---|---|
| Shipping in part | At least one generally available product has a PQC feature. Detection tooling does not count. |
| Planned or in preview | No generally available PQC feature, but a preview or an announced plan. |
| Detection tooling only | Sells tooling that finds classical cryptography, but no PQC was found in the products themselves. |
| No public position found | No PQC feature, plan or detection tooling found in public sources. |
<!-- END GENERATED: vocabularies -->
