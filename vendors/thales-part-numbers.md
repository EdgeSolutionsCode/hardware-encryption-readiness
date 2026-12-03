# Thales part numbers

Can each Thales part number get a post-quantum (ML-KEM) key exchange? 56 part numbers and models from 38 models: update 22, replace 28, unknown 6.

Generated from [data/catalog/thales.csv](../data/catalog/thales.csv), [data/releases/thales.csv](../data/releases/thales.csv) and [data/vendors/thales.csv](../data/vendors/thales.csv); every part number with its sources is in [part-numbers.csv](../part-numbers.csv). The product page is [Thales](thales.md).

## Can get it by a software update (22 models)

A release whose supported-model list names this model adds an ML-KEM key exchange. Most such features are opt-in, so turn them on after the update.

| Model | Model name | PQC release | Newest release |
|---|---|---|---|
| Luna Backup HSM 7 B700 | Luna Backup HSM 7 B700 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM 7 B750 | Luna Backup HSM 7 B750 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM 7 B790 | Luna Backup HSM 7 B790 | Luna HSM Firmware 7.9.3 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A700 | Luna Network HSM 7 A700 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S700 | Luna Network HSM 7 S700 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A750 | Luna Network HSM 7 A750 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S750 | Luna Network HSM 7 S750 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 A790 | Luna Network HSM 7 A790 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna Network HSM 7 S790 | Luna Network HSM 7 S790 | Luna HSM Firmware Firmware 7.9.0; Client 10.9.0; Appliance Software 7.9.0 | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A700 | Luna PCIe HSM 7 A700 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S700 | Luna PCIe HSM 7 S700 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A750 | Luna PCIe HSM 7 A750 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S750 | Luna PCIe HSM 7 S750 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 A790 | Luna PCIe HSM 7 A790 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna PCIe HSM 7 S790 | Luna PCIe HSM 7 S790 | Luna HSM Firmware 7.9.0 with Luna HSM Client 10.9.0 or newer | Luna HSM Firmware 7.9.3 |
| Luna Backup HSM T-30B | Luna Backup HSM T-30B | Luna HSM Firmware 7.15.1 | Luna HSM Firmware 7.15.1 |
| Luna Tablet HSM T-300 | Luna Tablet HSM T-300 | Luna HSM Firmware Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna Network HSM T-2000 | Luna Network HSM T-2000 | Luna HSM Firmware Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna PCIe HSM T-2000 | Luna PCIe HSM T-2000 | Luna HSM Firmware Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna Network HSM T-5000 | Luna Network HSM T-5000 | Luna HSM Firmware Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna PCIe HSM T-5000 | Luna PCIe HSM T-5000 | Luna HSM Firmware Firmware 7.15.0 | Luna HSM Firmware 7.15.1 |
| Luna USB HSM 7 | Luna USB HSM 7 | Luna HSM Firmware 7.9.2 | Luna HSM Firmware 7.9.3 |

## Needs replacement (10 models)

The newest release whose supported-model list names this model is older than the vendor's first release with an ML-KEM key exchange, or the vendor's own page puts the model or its whole product line at end of life or says it needs new hardware for PQC.

| Model | Model name | Part numbers | End of support | Why |
|---|---|---|---|---|
| Luna Remote Backup HSM for Government | Luna Remote Backup HSM for Government | 972-500024-001, 972-500050-001 and 972-500074-001 | 2026-12-31 | Thales lists Luna G5 HSMs for Government; Luna Remote Backup HSM (G5) as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| Luna G5 HSM for Government | Luna G5 HSM for Government | 972-500003-001, 972-500049-001, 972-500001-001 and 2 more | 2026-12-31 | Thales lists Luna G5 HSMs for Government; Luna Remote Backup HSM (G5) as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| Luna PCI-E 1700 for Government | Luna PCI-E 1700 for Government | 972-500007-001, 972-500008-001, 972-500005-001 and 1 more | 2023-12-31 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| Luna SA 1700 for Government | Luna SA 1700 for Government | 972-500013-001, 972-500014-001, 972-500011-001 and 3 more | 2023-12-31 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| SafeNet Network HSM 1700 | Luna Network HSM 5/6 1700 |  | 2022-09-01 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| SafeNet PCIe HSM 1700 | Luna PCIe HSM 5/6 1700 |  | 2022-09-01 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| Luna PCI-E 7000 for Government | Luna PCI-E 7000 for Government | 972-500010-001 and 972-500009-001 | 2023-12-31 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| Luna SA 7000 for Government | Luna SA 7000 for Government | 972-500020-001, 972-500052-001, 972-500017-001 and 1 more | 2023-12-31 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| SafeNet Network HSM 7000 | Luna Network HSM 5/6 7000 |  | 2022-09-01 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |
| SafeNet PCIe HSM 7000 | Luna PCIe HSM 5/6 7000 |  | 2022-09-01 | Thales lists Luna SA / Luna Network HSM 5 and 6; Luna PCIe HSM 5 and 6 as end of life, with no PQC. Basis: the vendor's end-of-life or end-of-sale notice. |

## Unknown (6 models)

No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line.

| Model | Model name | Why |
|---|---|---|
| Luna 100 | Luna 100 | No supported-release list in this repository names this model. Catalog note: Thales's Luna 8 Network HSM product brief lists the Luna 100 model with 1 container(s) and 128 MB key storage; it prints no orderable part number, so the model code stands in. Thales lists no Luna 8 PCIe or USB model numbers on a public page. Thales names no Luna 8 firmware release number on a public page, so no release row is given. |
| Luna 150 | Luna 150 | No supported-release list in this repository names this model. Catalog note: Thales's Luna 8 Network HSM product brief lists the Luna 150 model with up to 6 container(s) and 1024 MB key storage; it prints no orderable part number, so the model code stands in. Thales lists no Luna 8 PCIe or USB model numbers on a public page. Thales names no Luna 8 firmware release number on a public page, so no release row is given. |
| Luna 190 | Luna 190 | No supported-release list in this repository names this model. Catalog note: Thales's Luna 8 Network HSM product brief lists the Luna 190 model with up to 15 container(s) and 4096 MB key storage; it prints no orderable part number, so the model code stands in. Thales lists no Luna 8 PCIe or USB model numbers on a public page. Thales names no Luna 8 firmware release number on a public page, so no release row is given. |
| Luna Mini HSM T-400 | Luna Mini HSM T-400 | No supported-release list in this repository names this model. Catalog note: Thales TCT's Mini HSM page names the model T-400 and prints no orderable part number or ship date, so the model code stands in. Thales TCT announced the product on October 14, 2026. Thales TCT names no firmware release for the Mini HSM on a public page, so no release row is given. |
| Luna Backup HSM G5 | Luna Backup HSM G5 | Thales has no generally available ML-KEM key exchange for Luna USB HSM G5 and Luna Backup HSM G5 yet. Inferred from absence: no PQC firmware is listed for Luna USB HSM G5 or Luna Backup HSM G5 in the Thales documentation. |
| Luna USB HSM G5 | Luna USB HSM G5 | No supported-release list in this repository names this model. Catalog note: Thales's Luna 6.2.1 product overview lists the SafeNet USB HSM (Luna G5) in password- and PED-authenticated forms and prints no orderable part number. Thales publishes no lifecycle dates for it on a public page, and no public page lists firmware releases for the USB G5 itself; the Luna 7 notes mention it only as a source of keys to migrate. No public page gives a last supported firmware release for this model, so no release row is given. |
