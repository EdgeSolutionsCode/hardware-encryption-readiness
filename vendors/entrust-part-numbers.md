# Entrust part numbers

Can each Entrust part number get a post-quantum (ML-KEM) key exchange? 58 part numbers and models from 46 models: update 36, replace 15, unknown 7.

Generated from [data/catalog/entrust.csv](../data/catalog/entrust.csv), [data/releases/entrust.csv](../data/releases/entrust.csv) and [data/vendors/entrust.csv](../data/vendors/entrust.csv); every part number with its sources is in [part-numbers.csv](../part-numbers.csv). The product page is [Entrust](entrust.md).

## Can get it by a software update (24 models)

A release whose supported-model list names this model adds an ML-KEM key exchange. Most such features are opt-in, so turn them on after the update.

| Model | Model name | Part numbers | PQC release | Newest release | End of support |
|---|---|---|---|---|---|
| nShield Connect XC Base | nShield Connect XC Base | NH2075-B | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC Base Serial Console | nShield Connect XC Base Serial Console | NH2089-B | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC Base eIDAS CC | nShield Connect XC Base eIDAS CC | NH2089-B-CC | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield Connect XC High | nShield Connect XC High | NH2075-H | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC High Serial Console | nShield Connect XC High Serial Console | NH2089-H | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC High eIDAS CC | nShield Connect XC High eIDAS CC | NH2089-H-CC | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield Connect XC Medium | nShield Connect XC Medium | NH2075-M | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC Medium Serial Console | nShield Connect XC Medium Serial Console | NH2089-M | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 | 2027-12-31 |
| nShield Connect XC Medium eIDAS CC | nShield Connect XC Medium eIDAS CC | NH2089-M-CC | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield Solo XC Base | nShield Solo XC Base | NC3025E-B and NC4035E-B | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 | 2027-12-31 |
| nShield Solo XC Base CC | nShield Solo XC Base CC | NC3025E-B-CC and NC4035E-B-CC | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 |  |
| nShield Solo XC High | nShield Solo XC High | NC3025E-H and NC4035E-H | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 | 2027-12-31 |
| nShield Solo XC High CC | nShield Solo XC High CC | NC3025E-H-CC and NC4035E-H-CC | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 |  |
| nShield Solo XC Medium | nShield Solo XC Medium | NC3025E-M and NC4035E-M | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 | 2027-12-31 |
| nShield Solo XC Medium CC | nShield Solo XC Medium CC | NC3025E-M-CC and NC4035E-M-CC | nShield Firmware 13.8.3 | nShield Firmware 13.8.5 |  |
| nShield 5c Base | nShield 5c Base | NH2096-B | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield 5c High | nShield 5c High | NH2096-H | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield 5c Medium | nShield 5c Medium | NH2096-M | nShield Connect Image 13.9.0 | nShield Connect Image 13.9.8 |  |
| nShield 5s Base | nShield 5s Base | NC5536E-B | nShield Firmware 13.8.4 | nShield Firmware 13.8.6 |  |
| nShield 5s High | nShield 5s High | NC5536E-H | nShield Firmware 13.8.4 | nShield Firmware 13.8.6 |  |
| nShield 5s Medium | nShield 5s Medium | NC5536E-M | nShield Firmware 13.8.4 | nShield Firmware 13.8.6 |  |
| nShield 5c 10G Base | nShield 5c 10G Base | NH3010-B, NH3010-B-CC and NH3010-B-NTS | nShield Connect Image 14.0.4 | nShield Connect Image 14.0.4 |  |
| nShield 5c 10G High | nShield 5c 10G High | NH3010-H, NH3010-H-CC and NH3010-H-NTS | nShield Connect Image 14.0.4 | nShield Connect Image 14.0.4 |  |
| nShield 5c 10G Medium | nShield 5c 10G Medium | NH3010-M, NH3010-M-CC and NH3010-M-NTS | nShield Connect Image 14.0.4 | nShield Connect Image 14.0.4 |  |

## Needs replacement (15 models)

The newest release whose supported-model list names this model is older than the vendor's first release with an ML-KEM key exchange, or the vendor's own page puts the model or its whole product line at end of life or says it needs new hardware for PQC.

| Model | Model name | Part numbers | Newest release | Why |
|---|---|---|---|---|
| nShield Connect CLX Base | nShield Connect CLX Base | NH3003-B | nShield Connect Image 13.3.2 | The newest nShield Connect Image whose supported-model list names this model is 13.3.2; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect CLX High | nShield Connect CLX High | NH3003-H | nShield Connect Image 13.3.2 | The newest nShield Connect Image whose supported-model list names this model is 13.3.2; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect CLX Medium | nShield Connect CLX Medium | NH3003-M | nShield Connect Image 13.3.2 | The newest nShield Connect Image whose supported-model list names this model is 13.3.2; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Edge | nShield Edge |  | nShield Firmware 12.72.2 | The newest nShield Firmware whose supported-model list names this model is 12.72.2; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Solo 10+ | nShield Solo 10+ |  | nShield Firmware 12.50.2 | The newest nShield Firmware whose supported-model list names this model is 12.50.2; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect 500 | nShield Connect 500 |  | nShield Connect Image 12.50.4 | The newest nShield Connect Image whose supported-model list names this model is 12.50.4; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect Plus 500 | nShield Connect Plus 500 |  | nShield Connect Image 13.3.2 | The Entrust lifecycle page names nShield Connect Image 13.3.2 as the last release for this model; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Solo 500 | nShield Solo 500 |  | nShield Firmware 12.50.2 | The newest nShield Firmware whose supported-model list names this model is 12.50.2; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Solo Plus 500 | nShield Solo Plus 500 |  | nShield Firmware 13.3.1 | The Entrust lifecycle page names nShield Firmware 13.3.1 as the last release for this model; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect 1500 | nShield Connect 1500 |  | nShield Connect Image 12.50.4 | The newest nShield Connect Image whose supported-model list names this model is 12.50.4; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect Plus 1500 | nShield Connect Plus 1500 |  | nShield Connect Image 13.3.2 | The Entrust lifecycle page names nShield Connect Image 13.3.2 as the last release for this model; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect 6000 | nShield Connect 6000 |  | nShield Connect Image 12.50.4 | The newest nShield Connect Image whose supported-model list names this model is 12.50.4; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Connect Plus 6000 | nShield Connect Plus 6000 |  | nShield Connect Image 13.3.2 | The Entrust lifecycle page names nShield Connect Image 13.3.2 as the last release for this model; ML-KEM key exchange starts at nShield Connect Image Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Solo 6000 | nShield Solo 6000 |  | nShield Firmware 12.50.2 | The newest nShield Firmware whose supported-model list names this model is 12.50.2; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |
| nShield Solo Plus 6000 | nShield Solo Plus 6000 |  | nShield Firmware 13.3.1 | The Entrust lifecycle page names nShield Firmware 13.3.1 as the last release for this model; ML-KEM key exchange starts at nShield Firmware Firmware 13.8.0 (nCore); 13.8.3 (PKCS#11); Security World 13.9.9 (JCE). |

## Unknown (7 models)

No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line.

| Model | Model name | Part numbers | Why |
|---|---|---|---|
| nShield Connect XC Base Serial NITES | nShield Connect XC Base Serial NITES | NH2089-B-NTS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected by the end-of-sale announcement. No firmware list names this variant separately. |
| nShield Connect XC High Serial NITES | nShield Connect XC High Serial NITES | NH2089-H-NTS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected by the end-of-sale announcement. No firmware list names this variant separately. |
| nShield Connect XC Medium Serial NITES | nShield Connect XC Medium Serial NITES | NH2089-M-NTS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected by the end-of-sale announcement. No firmware list names this variant separately. |
| nShield Connect XC SCAP | nShield Connect XC SCAP |  | No supported-release list in this repository names this model. Catalog note: Entrust's nShield v13.9.6 HSM User Guide lists model number NH2082 as nShield Connect XC SCAP without a suffixed orderable part number. No firmware list names it separately. |
| nShield Issuance HSM Base | nShield Issuance HSM Base | NH2089-8k-ISS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected. The Connect declaration of conformity lists it as the Issuance nShield HSMi variant of Connect XC. No firmware list names it separately. |
| nShield Issuance HSM High | nShield Issuance HSM High | NH2089-16k-ISS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected. The Connect declaration of conformity lists it as the Issuance nShield HSMi variant of Connect XC. No firmware list names it separately. |
| nShield Solo XC TSOP | nShield Solo XC TSOP | NC4035E-B-TSS | No supported-release list in this repository names this model. Catalog note: Listed in Table 2 of Entrust's XC end-of-sale notice as not affected by the end-of-sale announcement. No firmware list names this variant separately. |
