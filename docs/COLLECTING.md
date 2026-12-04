# Collecting a vendor

How to research one vendor and bring the results into the repository. The field rules are in [SCHEMA.md](SCHEMA.md).

## 1. Set the scope

Start from the vendor's current product pages and list the product lines a business would run: hardware, software and services. If the vendor sells PCs or consumer gear next to data-center products, decide which lines the file covers and write that in the `scope` column of `data/registry.csv`. A new vendor needs its registry line before its file will import.

## 2. Read the vendor's own sources first

For each product line, look for:

- a PQC or quantum-readiness page, and any CNSA 2.0 page
- release notes and admin guides that name ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS, Kyber or Dilithium, or a hybrid group such as X25519MLKEM768
- FIPS 140-3 certificates and security policies, to see whether PQC sits inside the validated module
- end-of-life notices and supported-models lists for the release that adds PQC

Terms that find these pages: "post-quantum", "quantum-safe", "ML-KEM", "X25519MLKEM768", "FIPS 203", "ML-DSA", "LMS", "CNSA 2.0", plus the product name. Trade press and partner pages are useful leads. Cite them as `third-party` only when the vendor has published nothing on the point, and say so in `notes`.

## 3. Write one row per product, feature area and state

- **Generally available, preview or announced:** name the first version in `min_version`, the vendor's algorithm wording in `algorithms`, and whether it is on by default, works in FIPS mode, and runs hybrid. Write `unknown` when the source does not say.
- **Nothing found:** still write a row, with `none-found`, an empty `source_url`, and a `customer_action` that tells the reader what to ask the vendor.
- **Not supported:** use `not-supported` only for gear or a platform that cannot run the release that carries PQC, when the vendor says so or its end-of-life or end-of-sale notice covers it. Start `notes` with the matching basis sentence from SCHEMA.md and set `upgrade_path` to `replace-hardware` or `end-of-life`. An older version that can update in place is `none-found`, with `software-update` when a newer release has PQC and `none-announced` when none does; `end-of-life` is only for a product or model that is itself end of life. A model missing from a compatibility list, a blank table cell or anything else you infer is `none-found`, with a note saying so.
- **Behind a login or NDA:** do not sign in and do not ask for access. Record the login or request page in `source_url` and the kind of gate in `source_access`. The fact stays open in GAPS.md until it is public.

Name models. "FortiGate models on the FortiOS 7.6 supported-model list" is a useful row; "some older models" is not.

## 4. Check the claims

Where the vendor's marketing says "quantum-safe", "quantum-ready" or "post-quantum" and its documentation shows something narrower, write one factual sentence in `claim_check` that says what each page shows. Common gaps: AES-256 described as quantum-resistant while key exchange stays classical, a feature that is opt-in or off in FIPS mode, and a draft Kyber group described as ML-KEM. Do not rewrite the vendor's wording; quote it.

## 5. Fill in the import file

An import file is a CSV with the first 27 columns from SCHEMA.md. Import reads columns by header name, so their order does not matter. Name the file `<slug>.csv` to match `data/registry.csv`.

Before handing it over, check that:

- every row has the same number of columns
- every vocabulary value is one listed in SCHEMA.md
- dates are `YYYY-MM-DD` and `checked_date` is the day you read the page
- every link opens without signing in, or is recorded as gated

## 6. Import, validate and build

```
python3 tools/build.py import --dry-run path/to/<slug>.csv
python3 tools/build.py import path/to/<slug>.csv
python3 tools/build.py validate
python3 tools/build.py build
```

Import replaces `data/vendors/<slug>.csv` with the new rows. It normalizes values to the vocabularies, fills `pqc_algorithms` from `algorithms`, and lists each claim and source from the old file that the new rows no longer carry (`CHECK old claim not matched`, `CHECK old source not cited`). Resolve every one of those before you commit: carry the claim forward, or confirm in `notes` why it no longer holds.

Contributors run `validate` and open a pull request. Maintainers run `build` after merging, so the README counts and vendor pages change in one place.

## 7. Add part numbers

When a vendor publishes supported-model lists, its part numbers can get answers too. Add two more files, `data/catalog/<slug>.csv` and `data/releases/<slug>.csv`, in the columns from SCHEMA.md, one vendor at a time.

1. **Catalog.** Take part numbers from the vendor's public pages: its datasheets, ordering guides, end-of-sale and end-of-life notices, knowledge-base articles and hardware guides. Cite the page on each row. An ordering table lists the orderable part numbers: write one row each. Expand a placeholder such as FWF-70G-[RC] into one row per region code the datasheet lists, and say so in `notes`. A bundle of hardware and a service term is `bundle` only when the vendor's own page lists its part number; reseller pages carry prices and do not count. Add a `model` row for each model a supported-model list names when no public page gives its part numbers. No prices anywhere.
2. **Lifecycle.** Read the vendor's end-of-sale and end-of-support pages. Fill the dates and the replacement only from a page that opens without signing in. Otherwise put the page in `lifecycle_url`, its gate in `lifecycle_access`, and leave the dates empty.
3. **Releases.** Read the supported-model list of every release on every branch the catalog's models run, oldest model first. Write one row per model and branch with the first and last release that names the model, and list every release in `releases` when the model skips one. A model the vendor lists apart from its general releases, for a special build, goes in a `special` row. Set `basis` to `list` when the page names the model for each release or branch; `minimum` when it gives only a minimum release, such as a data sheet's; and `inferred` for anything else read from a page, with the page's own words in the first sentence of `notes`.
4. **Check the counts.** Every release row's model is in the catalog, and every catalog model has a release row or a note saying why not. Compare counts with the sources: models on the newest list, part numbers in each ordering table.
5. **Build and read the answers.** Run `python3 tools/build.py validate` and `python3 tools/build.py build`, then read `vendors/<slug>-part-numbers.md`. Each replace answer should name a release the vendor's lists support, and each unknown should say why.

Reading release notes for supported-model lists is mechanical and suits a script that keeps a copy of each page it reads. Ordering tables need a careful read: datasheets print placeholders, footnotes and the odd misprint. For scale, the Fortinet data covers 509 part numbers and models across 369 FortiGate, FortiSwitch and FortiAP models, read from the release notes of 289 releases and from 32 datasheets.
