# NetApp part numbers

Can each NetApp part number get a post-quantum (ML-KEM) key exchange? 79 part numbers and models from 79 models: update 45, replace 18, unknown 16.

Generated from [data/catalog/netapp.csv](../data/catalog/netapp.csv), [data/releases/netapp.csv](../data/releases/netapp.csv) and [data/vendors/netapp.csv](../data/vendors/netapp.csv); every part number with its sources is in [part-numbers.csv](../part-numbers.csv). The product page is [NetApp](netapp.md).

End-of-sale and end-of-support dates are behind a free account login: https://hwu.netapp.com/.

## Can get it by a software update (45 models)

A release whose supported-model list names this model adds an ML-KEM key exchange. Most such features are opt-in, so turn them on after the update.

| Model | Model name | PQC release | Newest release |
|---|---|---|---|
| AFF A1K | AFF A1K | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A20 | AFF A20 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A30 | AFF A30 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A50 | AFF A50 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A70 | AFF A70 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A90 | AFF A90 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A150 | AFF A150 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A250 | AFF A250 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A400 | AFF A400 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A700 | AFF A700 | ONTAP 9.18.1 | ONTAP 9.18.1 |
| AFF A800 | AFF A800 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF A900 | AFF A900 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C30 | AFF C30 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C60 | AFF C60 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C80 | AFF C80 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C250 | AFF C250 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C400 | AFF C400 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFF C800 | AFF C800 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFX 1K | AFX 1K | ONTAP 9.18.1 | ONTAP 9.19.1 |
| AFX 2K | AFX 2K | ONTAP 9.19.1 | ONTAP 9.19.1 |
| ASA A150 | ASA A150 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A250 | ASA A250 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA C250 | ASA C250 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A400 | ASA A400 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA C400 | ASA C400 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A800 | ASA A800 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA C800 | ASA C800 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A900 | ASA A900 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A1K | ASA A1K | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A20 | ASA A20 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A30 | ASA A30 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA C30 | ASA C30 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A50 | ASA A50 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A70 | ASA A70 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| ASA A90 | ASA A90 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS50 | FAS50 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS70 | FAS70 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS90 | FAS90 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS500f | FAS500f | ONTAP 9.18.1 | ONTAP 9.18.1 |
| FAS2750 | FAS2750 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS2820 | FAS2820 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS8300 | FAS8300 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS8700 | FAS8700 | ONTAP 9.18.1 | ONTAP 9.19.1 |
| FAS9000 | FAS9000 | ONTAP 9.18.1 | ONTAP 9.18.1 |
| FAS9500 | FAS9500 | ONTAP 9.18.1 | ONTAP 9.19.1 |

## Needs replacement (18 models)

The newest release whose supported-model list names this model is older than the vendor's first release with an ML-KEM key exchange, or the vendor's own page puts the model or its whole product line at end of life or says it needs new hardware for PQC.

| Model | Model name | Newest release | Why |
|---|---|---|---|
| AFF A200 | AFF A200 | ONTAP 9.11.1 | The NetApp lifecycle page names ONTAP 9.11.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF A300 | AFF A300 | ONTAP 9.16.1 | The NetApp lifecycle page names ONTAP 9.16.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF A320 | AFF A320 | ONTAP 9.14.1 | The NetApp lifecycle page names ONTAP 9.14.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF A700s | AFF A700s | ONTAP 9.14.1 | The NetApp lifecycle page names ONTAP 9.14.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF8020 | AFF8020 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF8040 | AFF8040 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF8060 | AFF8060 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| AFF8080 | AFF8080 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS2520 | FAS2520 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS2552 | FAS2552 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS2554 | FAS2554 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS2620 | FAS2620 | ONTAP 9.11.1 | The NetApp lifecycle page names ONTAP 9.11.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS2650 | FAS2650 | ONTAP 9.11.1 | The NetApp lifecycle page names ONTAP 9.11.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS8020 | FAS8020 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS8040 | FAS8040 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS8060 | FAS8060 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS8080 | FAS8080 | ONTAP 9.8 | The NetApp lifecycle page names ONTAP 9.8 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |
| FAS8200 | FAS8200 | ONTAP 9.16.1 | The NetApp lifecycle page names ONTAP 9.16.1 as the last release for this model; ML-KEM key exchange starts at ONTAP 9.18.1. |

## Unknown (16 models)

No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line.

| Model | Model name | Why |
|---|---|---|
| AFF A220 | AFF A220 | No supported-release list in this repository names this model. Catalog note: NetApp's end-of-availability page lists it as no longer available for purchase but still supported. No public NetApp page names the ONTAP releases that support this model. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| AFF C190 | AFF C190 | No supported-release list in this repository names this model. Catalog note: NetApp's end-of-availability page lists it as no longer available for purchase but still supported. No public NetApp page names the ONTAP releases that support this model. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| E2700 | NetApp E2700 | No supported-release list in this repository names this model. Catalog note: NetApp's page of earlier E-Series versions names the E2700 series. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| E2800 | NetApp E2800 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| E4000 | NetApp E4000 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| E5600 | NetApp E5600 | No supported-release list in this repository names this model. Catalog note: NetApp's page of earlier E-Series versions names the E5600 series. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| E5700 | NetApp E5700 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF50 | NetApp EF50 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF80 | NetApp EF80 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF280 | NetApp EF280 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF300 | NetApp EF300 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF300C | NetApp EF300C | No supported-release list in this repository names this model. Catalog note: NetApp's E-Series hardware overview lists the EF300C series. NetApp's What's new page says SANtricity OS 11.90R1 introduces the EF300C. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| EF560 | NetApp EF560 | No supported-release list in this repository names this model. Catalog note: NetApp's page of earlier E-Series versions names the EF560 series. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
| EF570 | NetApp EF570 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF600 | NetApp EF600 | NetApp has no generally available ML-KEM key exchange for SANtricity yet. |
| EF600C | NetApp EF600C | No supported-release list in this repository names this model. Catalog note: NetApp's E-Series hardware overview lists the EF600C series. NetApp's What's new page says SANtricity OS 11.90R1 introduces the EF600C. Orderable part numbers and end-of-availability and end-of-support dates are in NetApp Hardware Universe (hwu.netapp.com), which needs a free NetApp login. |
