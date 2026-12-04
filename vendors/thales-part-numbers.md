# Thales part numbers

Can each Thales part number get a post-quantum (ML-KEM) key exchange? 56 part numbers and models from 38 models: update 22, replace 28, unknown 6.

Generated from [data/catalog/thales.csv](../data/catalog/thales.csv), [data/releases/thales.csv](../data/releases/thales.csv) and [data/vendors/thales.csv](../data/vendors/thales.csv); every part number with its sources is in [part-numbers.csv](../part-numbers.csv). The product page is [Thales](thales.md).

## Can get it by a software update (22 models)

A release this model runs adds an ML-KEM key exchange. The Why column in part-numbers.csv says what shows that the model runs it: a vendor list that names the model for each release, a vendor page quoted in its own words, or, where it starts "Inferred:", a minimum release the vendor states. Most such features are opt-in, so turn them on after the update.

| Model | Model name | PQC release | Newest release |
|---|---|---|---|
| Luna Backup HSM 7 B700 | Luna Backup HSM 7 B700 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM 7 B750 | Luna Backup HSM 7 B750 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM 7 B790 | Luna Backup HSM 7 B790 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A700 | Luna Network HSM 7 A700 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S700 | Luna Network HSM 7 S700 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A750 | Luna Network HSM 7 A750 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S750 | Luna Network HSM 7 S750 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A790 | Luna Network HSM 7 A790 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S790 | Luna Network HSM 7 S790 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A700 | Luna PCIe HSM 7 A700 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S700 | Luna PCIe HSM 7 S700 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A750 | Luna PCIe HSM 7 A750 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S750 | Luna PCIe HSM 7 S750 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A790 | Luna PCIe HSM 7 A790 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S790 | Luna PCIe HSM 7 S790 | Luna HSM Firmware 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM T-30B | Luna Backup HSM T-30B | Luna HSM Firmware 7.15.1 | Luna HSM Firmware 7.15.1 |
| Luna Tablet HSM T-300 | Luna Tablet HSM T-300 | Luna HSM Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna Network HSM T-2000 | Luna Network HSM T-2000 | Luna HSM Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna PCIe HSM T-2000 | Luna PCIe HSM T-2000 | Luna HSM Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna Network HSM T-5000 | Luna Network HSM T-5000 | Luna HSM Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna PCIe HSM T-5000 | Luna PCIe HSM T-5000 | Luna HSM Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna USB HSM 7 | Luna USB HSM 7 | Luna HSM Firmware 7.9.2 | Luna HSM Firmware 7.9.3 |

## Needs replacement (10 models)

The model's newest release is older than the vendor's first release with an ML-KEM key exchange, or a vendor page, quoted in the Why column, puts the model or its product line at end of life or says it needs new hardware; the models that page covers are this repository's reading of it.

| Model | Model name | Part numbers | End of support | Why |
|---|---|---|---|---|
| Luna Remote Backup HSM for Government | Luna Remote Backup HSM for Government | 972-500024-001, 972-500050-001 and 972-500074-001 | 2026-12-31 | TCT end-of-sale notice: last order date March 31, 2025, 'Last Date of Support' December 31, 2026 (https://www.thalestct.com/luna-g5-hsm-and-luna-remote-backup-hsm-g5-end-of-sale-and-last-date-of-support-announcement/). This repository reads it as covering Luna G5 HSMs for Government; Luna Remote Backup HSM (G5), which cannot run a release with an ML-KEM key exchange. |
| Luna G5 HSM for Government | Luna G5 HSM for Government | 972-500003-001, 972-500049-001, 972-500001-001 and 2 more | 2026-12-31 | TCT end-of-sale notice: last order date March 31, 2025, 'Last Date of Support' December 31, 2026 (https://www.thalestct.com/luna-g5-hsm-and-luna-remote-backup-hsm-g5-end-of-sale-and-last-date-of-support-announcement/). This repository reads it as covering Luna G5 HSMs for Government; Luna Remote Backup HSM (G5), which cannot run a release with an ML-KEM key exchange. |
| Luna PCI-E 1700 for Government | Luna PCI-E 1700 for Government | 972-500007-001, 972-500008-001, 972-500005-001 and 1 more | 2023-12-31 | Thales TCT's end-of-sale and end-of-life notice for the Luna HSM for Government models says 'The Luna T-Series HSMs include the following features to allow easy migration from the legacy Luna for Government models to the new T-Series models:' and gives December 31, 2023 as the end of support (https://www.thalestct.com/luna-hsm-for-government-end-of-sale-and-end-of-life-announcement/). This repository reads it as covering Luna SA 1700 for Government, Luna SA 7000 for Government, Luna PCI-E 1700 for Government and Luna PCI-E 7000 for Government, which cannot run a release with an ML-KEM key exchange. |
| Luna SA 1700 for Government | Luna SA 1700 for Government | 972-500013-001, 972-500014-001, 972-500011-001 and 3 more | 2023-12-31 | Thales TCT's end-of-sale and end-of-life notice for the Luna HSM for Government models says 'The Luna T-Series HSMs include the following features to allow easy migration from the legacy Luna for Government models to the new T-Series models:' and gives December 31, 2023 as the end of support (https://www.thalestct.com/luna-hsm-for-government-end-of-sale-and-end-of-life-announcement/). This repository reads it as covering Luna SA 1700 for Government, Luna SA 7000 for Government, Luna PCI-E 1700 for Government and Luna PCI-E 7000 for Government, which cannot run a release with an ML-KEM key exchange. |
| SafeNet Network HSM 1700 | Luna Network HSM 5/6 1700 |  | 2022-09-01 | Thales' two-page 2020 migration brief says 'The Luna HSM 5/6 end of support date is September 1, 2022' and that Luna HSM 7 is backwards compatible with Luna 5/6 (https://cpl.thalesgroup.com/sites/default/files/content/solution\_briefs/field\_document/2020-10/time-to-migrate-to-thales-luna-hsm-7.pdf). This repository reads it as covering SafeNet Network HSM 1700, SafeNet Network HSM 7000, SafeNet PCIe HSM 1700 and SafeNet PCIe HSM 7000 (Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6), which cannot run a release with an ML-KEM key exchange. |
| SafeNet PCIe HSM 1700 | Luna PCIe HSM 5/6 1700 |  | 2022-09-01 | Thales' two-page 2020 migration brief says 'The Luna HSM 5/6 end of support date is September 1, 2022' and that Luna HSM 7 is backwards compatible with Luna 5/6 (https://cpl.thalesgroup.com/sites/default/files/content/solution\_briefs/field\_document/2020-10/time-to-migrate-to-thales-luna-hsm-7.pdf). This repository reads it as covering SafeNet Network HSM 1700, SafeNet Network HSM 7000, SafeNet PCIe HSM 1700 and SafeNet PCIe HSM 7000 (Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6), which cannot run a release with an ML-KEM key exchange. |
| Luna PCI-E 7000 for Government | Luna PCI-E 7000 for Government | 972-500010-001 and 972-500009-001 | 2023-12-31 | Thales TCT's end-of-sale and end-of-life notice for the Luna HSM for Government models says 'The Luna T-Series HSMs include the following features to allow easy migration from the legacy Luna for Government models to the new T-Series models:' and gives December 31, 2023 as the end of support (https://www.thalestct.com/luna-hsm-for-government-end-of-sale-and-end-of-life-announcement/). This repository reads it as covering Luna SA 1700 for Government, Luna SA 7000 for Government, Luna PCI-E 1700 for Government and Luna PCI-E 7000 for Government, which cannot run a release with an ML-KEM key exchange. |
| Luna SA 7000 for Government | Luna SA 7000 for Government | 972-500020-001, 972-500052-001, 972-500017-001 and 1 more | 2023-12-31 | Thales TCT's end-of-sale and end-of-life notice for the Luna HSM for Government models says 'The Luna T-Series HSMs include the following features to allow easy migration from the legacy Luna for Government models to the new T-Series models:' and gives December 31, 2023 as the end of support (https://www.thalestct.com/luna-hsm-for-government-end-of-sale-and-end-of-life-announcement/). This repository reads it as covering Luna SA 1700 for Government, Luna SA 7000 for Government, Luna PCI-E 1700 for Government and Luna PCI-E 7000 for Government, which cannot run a release with an ML-KEM key exchange. |
| SafeNet Network HSM 7000 | Luna Network HSM 5/6 7000 |  | 2022-09-01 | Thales' two-page 2020 migration brief says 'The Luna HSM 5/6 end of support date is September 1, 2022' and that Luna HSM 7 is backwards compatible with Luna 5/6 (https://cpl.thalesgroup.com/sites/default/files/content/solution\_briefs/field\_document/2020-10/time-to-migrate-to-thales-luna-hsm-7.pdf). This repository reads it as covering SafeNet Network HSM 1700, SafeNet Network HSM 7000, SafeNet PCIe HSM 1700 and SafeNet PCIe HSM 7000 (Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6), which cannot run a release with an ML-KEM key exchange. |
| SafeNet PCIe HSM 7000 | Luna PCIe HSM 5/6 7000 |  | 2022-09-01 | Thales' two-page 2020 migration brief says 'The Luna HSM 5/6 end of support date is September 1, 2022' and that Luna HSM 7 is backwards compatible with Luna 5/6 (https://cpl.thalesgroup.com/sites/default/files/content/solution\_briefs/field\_document/2020-10/time-to-migrate-to-thales-luna-hsm-7.pdf). This repository reads it as covering SafeNet Network HSM 1700, SafeNet Network HSM 7000, SafeNet PCIe HSM 1700 and SafeNet PCIe HSM 7000 (Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6), which cannot run a release with an ML-KEM key exchange. |

## Unknown (6 models)

No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line.

| Model | Model name | Why |
|---|---|---|
| Luna 100 | Luna 100 | Thales states Root of trust (ML-KEM, ML-DSA, LMS) for Luna 100 (https://cpl.thalesgroup.com/sites/default/files/content/product\_briefs/luna-8-network-hsm-pb.pdf). No public release list names this model, so only the release it runs is not known here. |
| Luna 150 | Luna 150 | Thales states Root of trust (ML-KEM, ML-DSA, LMS) for Luna 150 (https://cpl.thalesgroup.com/sites/default/files/content/product\_briefs/luna-8-network-hsm-pb.pdf). No public release list names this model, so only the release it runs is not known here. |
| Luna 190 | Luna 190 | Thales states Root of trust (ML-KEM, ML-DSA, LMS) for Luna 190 (https://cpl.thalesgroup.com/sites/default/files/content/product\_briefs/luna-8-network-hsm-pb.pdf). No public release list names this model, so only the release it runs is not known here. |
| Luna Mini HSM T-400 | Luna Mini HSM T-400 | No supported-release list in this repository names this model. Catalog note: Thales TCT's Mini HSM page names the model T-400 and prints no orderable part number or ship date, so the model code stands in. Thales TCT announced the product on October 14, 2026. Thales TCT names no firmware release for the Mini HSM on a public page, so no release row is given. |
| Luna Backup HSM G5 | Luna Backup HSM G5 | Inferred from absence: no PQC firmware is listed for Luna USB HSM G5 or Luna Backup HSM G5 in the Thales documentation. |
| Luna USB HSM G5 | Luna USB HSM G5 | No supported-release list in this repository names this model. Catalog note: Thales's Luna 6.2.1 product overview lists the SafeNet USB HSM (Luna G5) in password- and PED-authenticated forms and prints no orderable part number. Thales publishes no lifecycle dates for it on a public page, and no public page lists firmware releases for the USB G5 itself; the Luna 7 notes mention it only as a source of keys to migrate. No public page gives a last supported firmware release for this model, so no release row is given. Inferred from absence: no PQC firmware is listed for Luna USB HSM G5 or Luna Backup HSM G5 in the Thales documentation. |
