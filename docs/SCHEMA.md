# Data format

Each vendor has one CSV file, `data/vendors/<slug>.csv`. A row covers one product line, model, series or version for one feature area, such as TLS, SSH or firmware signing. `data/registry.csv` lists the vendors. A vendor can also have two part-number files, `data/catalog/<slug>.csv` and `data/releases/<slug>.csv`, described under [Part-number files](#part-number-files).

Everything else is generated from those files by `python3 tools/build.py build`. Do not edit generated files by hand; the next build overwrites them.

| File | Holds | Written by |
|---|---|---|
| `data/registry.csv` | One line per vendor: slug, name, category, domains, scope | Hand |
| `data/vendors/<slug>.csv` | The vendor's product rows | Hand, or `tools/build.py import` |
| `data/catalog/<slug>.csv` | The vendor's models and orderable part numbers | By hand, or by a script |
| `data/releases/<slug>.csv` | Which software releases each model runs | By hand, or by a script |
| `vendors.csv` | One summary line per vendor | Build |
| `products.csv` | Every product row from every vendor, with its category | Build |
| `vendors/<slug>.md` | One page per vendor | Build |
| `GAPS.md` | Open questions for each vendor | Build |
| `part-numbers.csv` | One answer per part number, for vendors with a catalog | Build |
| `vendors/<slug>-part-numbers.md` | The answers for one vendor, grouped by answer | Build |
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

The header is these 29 columns in this order. The first 27 are the import format described in [COLLECTING.md](COLLECTING.md); `pqc_algorithms` and `partner_confirmed` are filled in the repository.

| Column | What goes in it |
|---|---|
| `vendor` | The name from `data/registry.csv`. |
| `product_line` | Required. The product family as the vendor names it. |
| `model_or_series` | The models, series or versions the row covers. Name them; a reader matches their own gear against this column. |
| `part_number` | Part numbers or SKUs, when the source lists them. |
| `hardware_generation` | A generation or hardware revision, such as Gen12 or Rev. B. |
| `min_version` | The first version or release that has the feature, such as `IOS XE 26.1.1`. At most 80 characters. Explanations and where the version came from go in `notes`. On a product line with release rows it names one release, the one those rows are compared with; a second release the feature needs, such as a client or appliance version, goes in `notes`, and the validator rejects a value with more than one. An answer prints the software's name before it, unless it already starts with that name, with or without the vendor's name in front. A hotfix the release needs follows it, as in `R82 with Jumbo Hotfix Take 41`; it does not change the release's place in the order. Check Point's Gaia releases print as Check Point names them (82.0 is R82, 82.10 is R82.10), without the software's name. |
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

## Part-number files

Vendors publish PQC support per software release. Two more files per vendor turn that into an answer per part number:

1. `data/catalog/<slug>.csv` lists the models and orderable part numbers.
2. `data/releases/<slug>.csv` lists the software releases each model runs.
3. `data/vendors/<slug>.csv`, the vendor file above, says which release adds which PQC feature.

The build joins the three into `part-numbers.csv` and `vendors/<slug>-part-numbers.md`. A vendor without a catalog is answered by product row only. A release file needs a catalog file; a catalog file alone answers unknown for every part number.

### data/catalog/<slug>.csv

One row per orderable part number. A model with no orderable part number in a public source gets one row of kind `model`, with the model code in `part_number`. Each column of a model's rows that describes the model (`product_line`, `model_family`, `model_name`, `hardware_generation`, the lifecycle dates and `replacement`) must agree across them.

| Column | What goes in it |
|---|---|
| `vendor` | The name from `data/registry.csv`. |
| `product_line` | Required. The product family as the vendor names it, such as FortiGate or FortiWiFi. |
| `model_family` | The series the vendor's datasheet names, such as FortiGate 60F series. |
| `model` | Required. The model code as the vendor's supported-model lists write it, such as FG-60F. Release rows join on it. |
| `model_name` | The model's name in words, such as FortiGate 60F. The matcher accepts it. |
| `aliases` | Other ways the vendor writes the model, such as FGT-60F, separated by `; `. The matcher accepts them. |
| `part_number` | Required. The part number as the source writes it. Each is unique in the file once case, spaces and punctuation are set aside. |
| `kind` | Required. Hardware, bundle, hardware revision or model only. Vocabulary below. |
| `hardware_generation` | The vendor's generation name, such as F series or Gen12. |
| `description` | The source's own short description, such as "10x GE RJ45". |
| `end_of_sale` | `YYYY-MM-DD`, only from a public lifecycle source. |
| `end_of_support` | `YYYY-MM-DD`, only from a public lifecycle source. On or after `end_of_sale`. |
| `replacement` | The replacement model the vendor names, only from a public lifecycle source. |
| `lifecycle_url` | Where the vendor publishes lifecycle dates, public or not. |
| `lifecycle_access` | Who can read `lifecycle_url`, in the `source_access` vocabulary. When it is not `public`, the date and replacement columns stay empty and the answer points to the URL. |
| `source_url` | Required. A public page that lists the part number or model, such as a datasheet or a supported-model list. |
| `source_access` | Required, and `public`. A part number seen only behind a login stays out. |
| `checked_date` | Required. `YYYY-MM-DD` when the source was last read. |
| `notes` | Anything a reader needs to trust the row: how a printed value was read, which model a part number belongs to when the source does not say it plainly. |

### data/releases/<slug>.csv

One row per model, software branch and build.

| Column | What goes in it |
|---|---|
| `vendor` | The name from `data/registry.csv`. |
| `product_line` | Required. The `product_line` of the vendor-file rows for this software, such as FortiGate / FortiOS. The join takes PQC features from those rows. |
| `software` | Required. The software's name, such as FortiOS. |
| `model` | Required. A `model` from the catalog file. |
| `branch` | Required. The release train as two numbers, such as `7.6` or `17.12`. |
| `build` | Required. `general`, or `special` for a build the vendor lists apart from its general releases. Vocabulary below. |
| `basis` | Required. What the row rests on: `list` when a vendor page names the model for each release or for the branch, `minimum` when a page gives only the model's minimum release, `inferred` when the releases are read from what a page does say (a first release and no discontinuation, a minimum and a maximum, release notes for a whole series, a guide's software options). Vocabulary below. |
| `first_release` | Required. The first release on the branch whose list names the model. |
| `last_release` | Required. The last release on the branch whose list names the model. |
| `releases` | Every release whose list names the model, separated by `; `, oldest first, when the model skips any release between `first_release` and `last_release`. Empty when it is on every one. |
| `source_url` | Required. The supported-model list of `last_release`. For an older model that no public supported-model list covers, the vendor's lifecycle or end-of-life page when it names the model's last supported release; such a model has one row, at that release. For a model with no public list per release, the page the row rests on instead: a data sheet or compatibility page that prints a minimum release, an interoperability matrix that prints a minimum and a maximum, or release notes that cover the whole series. |
| `source_access` | Required, and `public`. A release matrix behind a login is recorded in the vendor file's gaps instead. |
| `checked_date` | Required. `YYYY-MM-DD` when the lists were last read. |
| `notes` | Where `first_release` comes from, and anything else about the lists. When `basis` is `minimum` or `inferred`, the first sentence says what the row rests on, in the page's terms: the data sheet and its minimum release, a matrix's minimum and maximum, the release a page says support is discontinued from, or the series the release notes cover. Answers quote it; see [How an answer is worked out](#how-an-answer-is-worked-out). |

### Rules the validator checks for these files

- Each file has exactly these columns in this order, in canonical CSV form, and is named after a vendor in `data/registry.csv`.
- Vocabulary columns hold listed values, dates are `YYYY-MM-DD`, and lifecycle dates fall between 1990 and 2100.
- Catalog and release sources are public, and a part number appears once in its catalog once case, spaces and punctuation are set aside.
- A `model` row repeats its model code in `part_number`.
- Dates and replacements need `lifecycle_access` `public`.
- Releases are on their row's branch, `first_release` is not after `last_release`, and a `releases` list runs from one to the other.
- A `list` row's notes do not give a minimum, a maximum, a first release ("supported beginning in"), a discontinuation ("no longer supported from") or a guide's software options; such a row is `minimum` or `inferred`.
- Every release row's model is in the catalog, and its `product_line` is in the vendor file.
- A released ML-KEM row in the vendor file for a product line with release rows has a release row that reaches its first release.
- A released ML-KEM row that names no catalog model applies to every model on its product line. When a product line and feature area have more than one such row and one of them names a model family, that row must name its catalog models, so one family does not take another's release and advice.
- Every catalog part number, as written and after the vendor's name, sent through `tools/match_inventory.py`, comes back as its own model with its own answer.
- A model, software, branch and build appear once.

### How an answer is worked out

For each part number, the build finds its model's release rows and the vendor-file rows for their product line. A feature is taken to carry into every later branch; a vendor-file row that names models records an exception or a limit, and those models' answers list it.

- **Update:** a general release whose list names the model adds an ML-KEM key exchange. The answer gives the first such release for that model, which can be later than the vendor's first release with the feature, and the feature's source. A special build counts only for a model no general release lists, and the answer says so. The answer also says when the feature is off in FIPS mode, and when the vendor's lifecycle page names the model's last release. When the catalog's end-of-support date had passed on the date its row was checked, the answer gives that date and says so, and the action starts by saying the vendor's support has ended. When a vendor-file row that names the model and a general row add the feature in the same release, the row that names the model gives the feature and the action. When rows for different feature areas start in the same release, the answer leads with the area that comes first in the vendor file. When the release row's `basis` is `inferred`, the answer quotes the row's notes instead of saying that a supported-model list names the model. When it is `minimum`, the answer starts "Inferred:", says the vendor publishes no public list of the models each release runs, quotes the notes, and leaves Newest release empty; the vendor page's section for these answers starts the same way. A data-at-rest feature (see Scope) is worded as the first release that supports the drive that carries it. When the model's first release is later than the row's `min_version` and the action names that release once, the action names the model's release instead; an action that also names a peer's release keeps the row's release for the peer.
- **Replace:** on each product line the model runs that has an ML-KEM row, the model's newest general release is older than that line's first release with an ML-KEM key exchange, and the line's release rows reach that release for some model; a release file that stops short of the feature decides nothing, and the validator reports it. When the vendor names only certain models for the feature, the answer says so and names them instead of a release. A supported-model list is the vendor's own statement of the models a release runs on; so is a lifecycle or end-of-life page that names a model's last supported release, and an answer that rests on that page says so. The answer gives the newest release and, where public, the end-of-support date. Otherwise it links the lifecycle page and names its gate. A model with no release that decides it also answers replace when a vendor-file row with no `min_version`, sourced to the vendor's own public page (`vendor-docs` or `vendor-announcement`), marks it or its whole product line `not-supported` with `upgrade_path` `end-of-life` or `replace-hardware`. That row names the model, or names none and has the model's product line. A row that names the model speaks before the release lists and before a row for its whole product line. The answer quotes the page's own sentence with its link, says that the models it covers are this repository's reading of it, and gives the row's `customer_action`. A row with a `min_version` counts only for a model it names that already runs that release, as when the vendor says other hardware cannot take the module that carries the feature; for any other model the release rows decide. A `none-found` row is an inference and never answers replace. A `minimum` release row is a floor, not the model's last release: it never answers replace, and it does not count toward the newest branch below.
- **Scope:** an ML-KEM row with `feature_area` `data-at-rest` runs inside the drive or module named in its `hardware_generation`. Every answer it decides says that it covers the drive's key hand-off and firmware checks, not host-to-array or management encryption, and a replace answer names the models the row lists instead of a release.
- **Unknown:** no general release lists the model, the vendor names only other models for its ML-KEM key exchange, or the vendor has no released ML-KEM key exchange for its product line. When a `none-found` row names the model, or its `model_or_series` is the model's family, the answer opens with the first sentence of its notes, so an inference the row records is printed with the answer, not taken as a basis for update. When the model has no release rows but a generally available row from the vendor's own public page names it, or names its product line or family in `model_or_series`, the answer says what the vendor states, for which models and from which release, and that only the release this model runs is not public. When the vendor has announced PQC for the product line, or has it in preview, the answer names that row's first release with its feature areas (or, when the row gives no release, what it covers) and links its source.
- **Not on a current branch:** an unknown model whose newest general release, on every software it runs, is on an older branch than the newest branch any model of that product line runs. The answer says only that the newest branch's list does not name the model, links that list, and gives the model's end-of-sale and end-of-support dates where they are public. Whether the vendor dropped the model or lists it elsewhere is for the vendor to say.

`tools/match_inventory.py` uses these answers for an inventory line whose part number or model is in a catalog, and then compares the line's version with the answer's release. It looks the text up as written first, then without a leading vendor name of one or more words, then without the vendor's own order prefix (PAN in PAN-PA-440, taken from the catalog's part numbers); of these, the lookup that sets aside the fewest trailing words wins, so PAN-PA-415-5G is the PA-415-5G. Model names are also indexed without the vendor's own leading words, so FlashSystem 9500 finds IBM FlashSystem 9500. A model name or alias is also indexed without a trailing parenthesis when every model under that name is in one model family, so FlashSystem 5035 finds IBM FlashSystem 5035 (model 3N2). A bare number given as another name for a model is not looked up, since other products carry the same numbers. A release written with fewer parts compares equal to the same release with zeros (R82 and 82.0), and when the answer's release names a Jumbo Hotfix take, the line's version must name that take or a later one.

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
| `none-found` | None found | No public statement was found. This does not mean the vendor has no plan. |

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

### kind (data/catalog)

| Value | Shown as | Meaning |
|---|---|---|
| `hardware` | Hardware | The appliance's own orderable part number, including regional, power, high-availability and other variants the vendor sells under their own number. |
| `bundle` | Bundle | One orderable part number for the appliance together with support or security services for a term. |
| `revision` | Hardware revision | A part number on the unit's label that marks a hardware revision, when the vendor ties releases to it. |
| `model` | Model only | A model the vendor names in a supported-models list or lifecycle page, with no orderable part number found in a public source. The model code stands in for the part number. |

### build (data/releases)

| Value | Shown as | Meaning |
|---|---|---|
| `general` | General release | The release's own supported-model list names the model. |
| `special` | Special build | The vendor lists the model apart from the general releases, for a special build of the release, such as one made for new hardware. |

### basis (data/releases)

| Value | Shown as | Meaning |
|---|---|---|
| `list` | Listed | A vendor page names the model for each release, or for the branch, that the row covers: a supported-model list, a hardware table, or a lifecycle page that names the last release. |
| `minimum` | Minimum only | A vendor page gives only the model's minimum release, such as a data sheet's. The row is a floor, not the model's last release: it never answers replace, and an update that rests on it says it is inferred. |
| `inferred` | Inferred | The releases are inferred from what a page does say: a first release and no discontinuation, a range or a minimum and maximum, release notes that cover a whole series or family, or a guide's software options. Answers quote the row's notes. |

### Answer (part-numbers.csv)

| Value | Shown as | Meaning |
|---|---|---|
| `update` | Update | A release this model runs adds an ML-KEM key exchange. The Why column in part-numbers.csv says what shows that the model runs it: a vendor list that names the model for each release, a vendor page quoted in its own words, or, where it starts "Inferred:", a minimum release the vendor states. Most such features are opt-in, so turn them on after the update. |
| `replace` | Replace | The model's newest release is older than the vendor's first release with an ML-KEM key exchange, or a vendor page, quoted in the Why column, puts the model or its product line at end of life or says it needs new hardware; the models that page covers are this repository's reading of it. |
| `unknown` | Unknown | No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line. |

### Vendor status (derived)

| Status | Rule |
|---|---|
| Shipping in part | At least one generally available product has a PQC feature. Detection tooling does not count. |
| Planned or in preview | No generally available PQC feature, but a preview or an announced plan. |
| Detection tooling only | Sells tooling that finds classical cryptography, but no PQC was found in the products themselves. |
| No public position found | No PQC feature, plan or detection tooling found in public sources. |
<!-- END GENERATED: vocabularies -->
