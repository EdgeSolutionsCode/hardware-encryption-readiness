# Collecting a vendor

How to research one vendor and bring the results into the repository. It works for a person with a browser or for a research agent. The field rules are in [SCHEMA.md](SCHEMA.md).

## 1. Set the scope

Start from the vendor's current product pages and list the product lines a business would run: hardware, software and services. If the vendor sells PCs or consumer gear next to data-center products, decide which lines the file covers and write that in the `scope` column of `data/registry.csv`. A new vendor needs its registry line before its file will import.

## 2. Read the vendor's own sources first

For each product line, look for:

- a PQC or quantum-readiness page, and any CNSA 2.0 page
- release notes and admin guides that name ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS, Kyber or Dilithium, or a hybrid group such as X25519MLKEM768
- FIPS 140-3 certificates and security policies, to see whether PQC sits inside the validated module
- end-of-life notices and supported-models lists for the release that adds PQC

Search terms that find these pages: "post-quantum", "quantum-safe", "ML-KEM", "X25519MLKEM768", "FIPS 203", "ML-DSA", "LMS", "CNSA 2.0", plus the product name. Trade press and partner pages are useful leads. Cite them as `third-party` only when the vendor has published nothing on the point, and say so in `notes`.

## 3. Write one row per product, feature area and state

- **Generally available, preview or announced:** name the first version in `min_version`, the vendor's algorithm wording in `algorithms`, and whether it is on by default, works in FIPS mode, and runs hybrid. Write `unknown` when the source does not say.
- **Nothing found:** still write a row, with `none-found`, an empty `source_url`, and a `customer_action` that tells the reader what to ask the vendor.
- **Not supported:** use `not-supported` only for gear or a platform that cannot run the release that carries PQC, when the vendor says so or its end-of-life or end-of-sale notice covers it. Start `notes` with the matching basis sentence from SCHEMA.md and set `upgrade_path` to `replace-hardware` or `end-of-life`. An older version that can update in place is `none-found`, with `software-update` when a newer release has PQC and `none-announced` when none does; `end-of-life` is only for a product or model that is itself end of life. A model missing from a compatibility list, a blank table cell or anything else you infer is `none-found`, with a note saying so.
- **Behind a login or NDA:** do not sign in and do not ask for access. Record the login or request page in `source_url` and the kind of gate in `source_access`. The fact stays open in GAPS.md until it is public.

Name models. "FortiGate models on the FortiOS 7.6 supported-model list" is a useful row; "some older models" is not.

## 4. Check the claims

Where the vendor's marketing says "quantum-safe", "quantum-ready" or "post-quantum" and its documentation shows something narrower, write one factual sentence in `claim_check` that says what each page shows. Common gaps: AES-256 described as quantum-resistant while key exchange stays classical, a feature that is opt-in or off in FIPS mode, and a draft Kyber group described as ML-KEM. Do not rewrite the vendor's wording; quote it.

## 5. Fill in the collector file

A collector file is a CSV with the first 27 columns from SCHEMA.md. Import reads columns by header name, so their order does not matter. Name the file `<slug>.csv` to match `data/registry.csv`.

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
