# Contributing

Corrections and new detail are welcome from anyone: vendors, partners, customers and researchers. Vendors change PQC support often, so the most useful contribution is a public link that shows a row is out of date.

## Public facts only

Everything here is public. Send only what is already published, or what you are allowed to make public. Do not send anything under NDA, unreleased roadmap detail, pricing, or customer or deal information. The validator rejects prices and confidentiality markings, and maintainers remove anything else that does not belong.

## Three ways to help

1. **Open an issue.** Use "Vendor correction or detail" to fix or add a row, or "Ask about a product" to ask whether a model, part number or firmware version supports post-quantum cryptography; answers go back into the data. Both give the vendor, the product and models, what is wrong or missing, and a public link. This is the easiest route, and the right one for answering a question in [GAPS.md](GAPS.md).
2. **Edit a vendor file** in a pull request: `data/vendors/<slug>.csv`. The fields and their rules are in [docs/SCHEMA.md](docs/SCHEMA.md).
3. **Add a vendor**: add a line to `data/registry.csv`, then follow [docs/COLLECTING.md](docs/COLLECTING.md) to research it and import the rows.

## If you work for the vendor or a partner

You can confirm a fact in a public issue even when no public page states it yet. Say what you are confirming and your role. A maintainer records the confirmation on the row as organization, role, date and issue link; no personal names are recorded. A public page is still better, because readers can check it.

## Pull requests

Run the validator before you open a pull request:

```
python3 tools/build.py validate
```

It needs Python 3.8 or later and nothing else. The same check runs on every pull request.

Edit only `data/` and the docs. `vendors.csv`, `products.csv`, `GAPS.md`, the `vendors/` pages and the counts in the README are generated; maintainers regenerate them after merging so that two pull requests do not conflict over the counts.

Keep the voice plain. State what the source says and link it. Where a vendor's marketing and its documentation differ, the `claim_check` column records both, quoted, without commentary.

## License

By contributing, you agree that your contribution is licensed under the terms in [LICENSE](LICENSE): CC BY 4.0 for data and documentation, MIT for the scripts.
