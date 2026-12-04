# Fortinet part numbers

Can each Fortinet part number get a post-quantum (ML-KEM) key exchange? 509 part numbers and models from 369 models: update 300, replace 75, unknown 134.

Generated from [data/catalog/fortinet.csv](../data/catalog/fortinet.csv), [data/releases/fortinet.csv](../data/releases/fortinet.csv) and [data/vendors/fortinet.csv](../data/vendors/fortinet.csv); every part number with its sources is in [part-numbers.csv](../part-numbers.csv). The product page is [Fortinet](fortinet.md).

End-of-sale and end-of-support dates are behind a customer support portal: https://support.fortinet.com/support/#/lifecycle.

## Can get it by a software update (160 models)

A release this model runs adds an ML-KEM key exchange. The Why column in part-numbers.csv says what shows that the model runs it: a vendor list that names the model for each release, a vendor page quoted in its own words, or, where it starts "Inferred:", a minimum release the vendor states. Most such features are opt-in, so turn them on after the update.

| Model | Model name | Part numbers | PQC release | Newest release | Limits |
|---|---|---|---|---|---|
| FFW-1801F | FortiFirewall 1801F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-2600F | FortiFirewall 2600F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-3001F | FortiFirewall 3001F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-3501F | FortiFirewall 3501F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-3980E | FortiFirewall 3980E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-4200F | FortiFirewall 4200F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-4400F | FortiFirewall 4400F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-4401F | FortiFirewall 4401F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FFW-4801F | FortiFirewall 4801F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-30G | FortiGate 30G |  | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FG-31G | FortiGate 31G |  | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FG-40F | FortiGate 40F | FG-40F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-40F-3G4G | FortiGate 40F-3G4G | FG-40F-3G4G-HA | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-50G | FortiGate 50G |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-50G-DSL | FortiGate 50G-DSL |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-50G-SFP | FortiGate 50G-SFP |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-50G-SFP-POE | FortiGate 50G-SFP-POE |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-50G-5G | FortiGate 50G-5G |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-51G | FortiGate 51G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-51G-SFP-POE | FortiGate 51G-SFP-POE |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-51G-5G | FortiGate 51G-5G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-60F | FortiGate 60F | FG-60F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. TLS from 8.0.0: Proxy-mode PQC deep inspection is not available on these 2 GB RAM models. |
| FG-61F | FortiGate 61F | FG-61F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FG-70F | FortiGate 70F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-70G | FortiGate 70G |  | FortiOS 7.6.5 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FG-70G-POE | FortiGate 70G-POE |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FG-71F | FortiGate 71F | FG-71F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-71G | FortiGate 71G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-71G-POE | FortiGate 71G-POE |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-80F | FortiGate 80F | FG-80F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-80F-BP | FortiGate 80F-BP |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-80F-DSL | FortiGate 80F-DSL | FG-80F-DSL-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-80F-POE | FortiGate 80F-POE | FG-80F-POE-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-81F | FortiGate 81F | FG-81F-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-81F-POE | FortiGate 81F-POE | FG-81F-POE-HA | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-90G | FortiGate 90G |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FG-91G | FortiGate 91G |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FG-100F | FortiGate 100F | P24589-20 | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-101F | FortiGate 101F | P24605-20 | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-120G | FortiGate 120G |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-121G | FortiGate 121G |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-200E | FortiGate 200E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-200F | FortiGate 200F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-200G | FortiGate 200G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-201E | FortiGate 201E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-201F | FortiGate 201F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-201G | FortiGate 201G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FG-300E | FortiGate 300E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-301E | FortiGate 301E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-400E | FortiGate 400E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-400E-BP | FortiGate 400E-BP |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-400F | FortiGate 400F | FG-400F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-400G | FortiGate 400G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-401E | FortiGate 401E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-401F | FortiGate 401F | FG-401F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-401G | FortiGate 401G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-500E | FortiGate 500E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-501E | FortiGate 501E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-600E | FortiGate 600E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-600F | FortiGate 600F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-601E | FortiGate 601E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-601F | FortiGate 601F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-700G | FortiGate 700G |  | FortiOS 7.6.5 | FortiOS 8.0.3 |  |
| FG-701G | FortiGate 701G |  | FortiOS 7.6.5 | FortiOS 8.0.3 |  |
| FG-800D | FortiGate 800D |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-900D | FortiGate 900D |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-900G | FortiGate 900G | FG-900G-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-901G | FortiGate 901G | FG-901G-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1000D | FortiGate 1000D |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1000F | FortiGate 1000F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1001F | FortiGate 1001F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1100E | FortiGate 1100E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1101E | FortiGate 1101E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1800F | FortiGate 1800F | FG-1800F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-1801F | FortiGate 1801F | FG-1801F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2000E | FortiGate 2000E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2200E | FortiGate 2200E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2201E | FortiGate 2201E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2500E | FortiGate 2500E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2600F | FortiGate 2600F | FG-2600F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-2601F | FortiGate 2601F | FG-2601F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3000D | FortiGate 3000D |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-3000F | FortiGate 3000F | FG-3000F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3000G | FortiGate 3000G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-3001F | FortiGate 3001F | FG-3001F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3001G | FortiGate 3001G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-3100D | FortiGate 3100D |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-3200D | FortiGate 3200D |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-3200F | FortiGate 3200F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3201F | FortiGate 3201F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3300E | FortiGate 3300E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3301E | FortiGate 3301E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3400E | FortiGate 3400E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3401E | FortiGate 3401E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3500F | FortiGate 3500F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3500G | FortiGate 3500G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-3501F | FortiGate 3501F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3501G | FortiGate 3501G |  | FortiOS 7.6.8 | FortiOS 8.0.3 |  |
| FG-3600E | FortiGate 3600E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3601E | FortiGate 3601E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3700D | FortiGate 3700D |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-3700F | FortiGate 3700F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3701F | FortiGate 3701F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3800G | FortiGate 3800G | FG-3800G-DC | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FG-3801G | FortiGate 3801G | FG-3801G-DC | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FG-3960E | FortiGate 3960E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-3980E | FortiGate 3980E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4200F | FortiGate 4200F | FG-4200F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4201F | FortiGate 4201F | FG-4201F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4400F | FortiGate 4400F | FG-4400F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4401F | FortiGate 4401F | FG-4401F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4800F | FortiGate 4800F | FG-4800F-DC | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-4801F | FortiGate 4801F | FG-4801F-DC, FG-4801F-NEBS and FG-4801F-DC-NEBS | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-5001E | FortiGate 5001E |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-5001E1 | FortiGate 5001E1 |  | FortiOS 7.6.1 | FortiOS 7.6.9 |  |
| FG-6000F | FortiGate 6000F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-6001F | FortiGate 6001F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-6300F | FortiGate 6300F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-6301F | FortiGate 6301F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-6500F | FortiGate 6500F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-6501F | FortiGate 6501F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7000E | FortiGate 7000E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7000F | FortiGate 7000F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7030E | FortiGate 7030E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7040E | FortiGate 7040E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7060E | FortiGate 7060E |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7081F | FortiGate 7081F | FG-7081F-DC, FG-7081F-DC-CH, FG-7081F-2 and 2 more | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FG-7121F | FortiGate 7121F | FG-7121F-2, FG-7121F-DC, FG-7121F-CH and 1 more | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FGR-50G-5G | FortiGate Rugged 50G-5G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FGR-60F | FortiGate Rugged 60F | P25210-21 | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FGR-60G | FortiGate Rugged 60G |  | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FGR-60F-3G4G | FortiGate Rugged 60F-3G4G | P25587-21 | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FGR-60G-5G | FortiGate Rugged 60G-5G |  | FortiOS 7.6.9 | FortiOS 8.0.3 |  |
| FGR-60G-5G-M12 | FortiGate Rugged 60G-5G-M12 |  | FortiOS 7.6.9 | FortiOS 8.0.3 |  |
| FGR-60G-M12 | FortiGate Rugged 60G-M12 |  | FortiOS 7.6.9 | FortiOS 8.0.3 |  |
| FGR-70F | FortiGate Rugged 70F |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FGR-70G | FortiGate Rugged 70G |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FGR-70F-3G4G | FortiGate Rugged 70F-3G4G |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FGR-70G-5G | FortiGate Rugged 70G-5G |  | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FGR-70G-5G-Dual | FortiGate Rugged 70G-5G-Dual |  | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FWF-30G | FortiWiFi 30G | FWF-30G-A, FWF-30G-B, FWF-30G-D and 9 more | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FWF-31G | FortiWiFi 31G | FWF-31G-A, FWF-31G-B, FWF-31G-D and 9 more | FortiOS 7.6.7 | FortiOS 8.0.3 |  |
| FWF-40F | FortiWiFi 40F |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-40F-3G4G | FortiWiFi 40F-3G4G |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-50G | FortiWiFi 50G | FWF-50G-A, FWF-50G-B, FWF-50G-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-50G-DSL | FortiWiFi 50G-DSL | FWF-50G-DSL-A, FWF-50G-DSL-B, FWF-50G-DSL-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-50G-SFP | FortiWiFi 50G-SFP | FWF-50G-SFP-A, FWF-50G-SFP-B, FWF-50G-SFP-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-50G-5G | FortiWiFi 50G-5G | FWF-50G-5G-II | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-51G | FortiWiFi 51G | FWF-51G-A, FWF-51G-B, FWF-51G-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FWF-60F | FortiWiFi 60F |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-61F | FortiWiFi 61F |  | FortiOS 7.6.1 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-70G | FortiWiFi 70G | FWF-70G-A, FWF-70G-B, FWF-70G-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-70G-POE | FortiWiFi 70G-POE |  | FortiOS 7.6.4 | FortiOS 8.0.3 | TLS from 7.6.5: Agentless VPN PQC is not available on these models. |
| FWF-71G | FortiWiFi 71G | FWF-71G-A, FWF-71G-B, FWF-71G-D and 9 more | FortiOS 7.6.4 | FortiOS 8.0.3 |  |
| FWF-80F-2R | FortiWiFi 80F-2R |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FWF-80F-2R-3G4G-DSL | FortiWiFi 80F-2R-3G4G-DSL |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FWF-81F-2R | FortiWiFi 81F-2R |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FWF-81F-2R-POE | FortiWiFi 81F-2R-POE |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FWF-81F-2R-3G4G-DSL | FortiWiFi 81F-2R-3G4G-DSL |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |
| FWF-81F-2R-3G4G-POE | FortiWiFi 81F-2R-3G4G-POE |  | FortiOS 7.6.1 | FortiOS 8.0.3 |  |

## Needs replacement (75 models)

The model's newest release is older than the vendor's first release with an ML-KEM key exchange, or a vendor page, quoted in the Why column, puts the model or its product line at end of life or says it needs new hardware; the models that page covers are this repository's reading of it.

| Model | Model name | Newest release | Why |
|---|---|---|---|
| FG-30D | FortiGate 30D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-30D-POE | FortiGate 30D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-30E | FortiGate 30E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-30E-MG | FortiGate 30E-MG | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-30E\_3G4G\_INTL | FortiGate 30E-3G4G-INTL | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-30E\_3G4G\_NAM | FortiGate 30E-3G4G-NAM | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-50E | FortiGate 50E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-51E | FortiGate 51E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-52E | FortiGate 52E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60D | FortiGate 60D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60D-POE | FortiGate 60D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60E | FortiGate 60E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60E-DSL | FortiGate 60E-DSL | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60E-DSLJ | FortiGate 60E-DSLJ | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-60E-POE | FortiGate 60E-POE | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-61E | FortiGate 61E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-70D | FortiGate 70D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-70D-POE | FortiGate 70D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-80D | FortiGate 80D | FortiOS 6.2.7 | The newest FortiOS whose supported-model list names this model is 6.2.7; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-80E | FortiGate 80E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-80E-POE | FortiGate 80E-POE | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-81E | FortiGate 81E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-81E-POE | FortiGate 81E-POE | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-90D | FortiGate 90D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-90D-POE | FortiGate 90D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-90E | FortiGate 90E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-91E | FortiGate 91E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-92D | FortiGate 92D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-94D-POE | FortiGate 94D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-98D-POE | FortiGate 98D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-100D | FortiGate 100D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-100E | FortiGate 100E | FortiOS 7.2.14 | The newest FortiOS whose supported-model list names this model is 7.2.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-100EF | FortiGate 100EF | FortiOS 7.2.14 | The newest FortiOS whose supported-model list names this model is 7.2.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-101E | FortiGate 101E | FortiOS 7.2.14 | The newest FortiOS whose supported-model list names this model is 7.2.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-140D | FortiGate 140D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-140D-POE | FortiGate 140D-POE | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-140E | FortiGate 140E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-140E-POE | FortiGate 140E-POE | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-200D | FortiGate 200D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-200D-POE | FortiGate 200D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-240D | FortiGate 240D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-240D-POE | FortiGate 240D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-280D-POE | FortiGate 280D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-300D | FortiGate 300D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-400D | FortiGate 400D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-500D | FortiGate 500D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-600D | FortiGate 600D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-1200D | FortiGate 1200D | FortiOS 7.0.19 | The newest FortiOS whose supported-model list names this model is 7.0.19; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-1500D | FortiGate 1500D | FortiOS 7.2.14 | The newest FortiOS whose supported-model list names this model is 7.2.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-1500DT | FortiGate 1500DT | FortiOS 7.2.14 | The newest FortiOS whose supported-model list names this model is 7.2.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-3800D | FortiGate 3800D | FortiOS 7.0.19 | The newest FortiOS whose supported-model list names this model is 7.0.19; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-3810D | FortiGate 3810D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-3815D | FortiGate 3815D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FG-5001D | FortiGate 5001D | FortiOS 6.4.16 | The newest FortiOS whose supported-model list names this model is 6.4.16; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FGR-30D | FortiGate Rugged 30D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FGR-35D | FortiGate Rugged 35D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FGR-60D | FortiGate Rugged 60D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FGR-90D | FortiGate Rugged 90D | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-30D | FortiWiFi 30D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-30D-POE | FortiWiFi 30D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-30E | FortiWiFi 30E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-30E\_3G4G\_INTL | FortiWiFi 30E-3G4G-INTL | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-30E\_3G4G\_NAM | FortiWiFi 30E-3G4G-NAM | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-50E | FortiWiFi 50E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-50E-2R | FortiWiFi 50E-2R | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-51E | FortiWiFi 51E | FortiOS 6.2.17 | The newest FortiOS whose supported-model list names this model is 6.2.17; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-60D | FortiWiFi 60D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-60D-POE | FortiWiFi 60D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-60E | FortiWiFi 60E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-60E-DSL | FortiWiFi 60E-DSL | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-60E-DSLJ | FortiWiFi 60E-DSLJ | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-61E | FortiWiFi 61E | FortiOS 7.4.14 | The newest FortiOS whose supported-model list names this model is 7.4.14; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-90D | FortiWiFi 90D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-90D-POE | FortiWiFi 90D-POE | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |
| FWF-92D | FortiWiFi 92D | FortiOS 6.0.18 | The newest FortiOS whose supported-model list names this model is 6.0.18; ML-KEM key exchange starts at FortiOS 7.6.1. |

## Unknown (134 models)

No general release list here names this model, the vendor names only other models for its ML-KEM key exchange, or the vendor has not released one for this product line. 54 of these models are not on a current branch: their newest release is on an older branch than the newest one for their software.

| Model | Model name | Why |
|---|---|---|
| FAP-14C | FortiAP 14C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-21D | FortiAP 21D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-23JF | FortiAP 23JF | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-23JK | FortiAP 23JK | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-24D | FortiAP 24D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-25D | FortiAP 25D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-112D | FortiAP 112D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-221C | FortiAP 221C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-221E | FortiAP 221E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-221K | FortiAP 221K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-222C | FortiAP 222C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-222E | FortiAP 222E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-222KL | FortiAP 222KL | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-223C | FortiAP 223C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-223E | FortiAP 223E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-224D | FortiAP 224D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-224E | FortiAP 224E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-231E | FortiAP 231E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-231F | FortiAP 231F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) and FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) do not name this model; its newest listed releases are FortiAP 7.6.5 and FortiAP-W2 6.4.0. |
| FAP-231G | FortiAP 231G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-231K | FortiAP 231K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-233G | FortiAP 233G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-234F | FortiAP 234F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-234G | FortiAP 234G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-241K | FortiAP 241K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-243K | FortiAP 243K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-244K | FortiAP 244K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-320C | FortiAP 320C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-321C | FortiAP 321C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 6.0.6. |
| FAP-321E | FortiAP 321E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-W2 6.4.10. |
| FAP-421E | FortiAP 421E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-W2 6.4.10. |
| FAP-423E | FortiAP 423E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-W2 6.4.10. |
| FAP-431F | FortiAP 431F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) and FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) do not name this model; its newest listed releases are FortiAP 7.6.5 and FortiAP-W2 6.4.0. |
| FAP-431G | FortiAP 431G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-432F | FortiAP 432F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-432FR | FortiAP 432FR | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-432G | FortiAP 432G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-433F | FortiAP 433F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) and FortiAP-W2 7.4 list (https://docs.fortinet.com/document/fortiap/7.4.6/fortiap-w2-release-notes/739095/introduction) do not name this model; its newest listed releases are FortiAP 7.6.5 and FortiAP-W2 6.4.0. |
| FAP-433G | FortiAP 433G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-441K | FortiAP 441K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-443K | FortiAP 443K | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-831F | FortiAP 831F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP 8.0 list (https://docs.fortinet.com/document/fortiap/8.0.1/fortiap-release-notes/720334/introduction) does not name this model; its newest listed release is FortiAP 7.6.5. |
| FAP-S221E | FortiAP S221E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-S223E | FortiAP S223E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-S311C | FortiAP S311C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S313C | FortiAP S313C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S321C | FortiAP S321C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S321CR | FortiAP S321CR | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S322C | FortiAP S322C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S322CR | FortiAP S322CR | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S323C | FortiAP S323C | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S323CR | FortiAP S323CR | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). Not on a current branch: the FortiAP-S 6.4 list (https://docs.fortinet.com/document/fortiap/6.4.10/fortiap-s-and-fortiap-w2-release-notes/739095/introduction) does not name this model; its newest listed release is FortiAP-S 6.0.6. |
| FAP-S421E | FortiAP S421E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-S422E | FortiAP S422E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FAP-S423E | FortiAP S423E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiAP. Announced or in preview: FortiAP / FortiWiFi (CAPWAP). |
| FG-2201E-ACDC | FortiGate 2201E-ACDC | No general release lists this model; the vendor lists it only for a special build of FortiOS 6.4.8, which has no ML-KEM key exchange. |
| FG-3000F-ACDC | FortiGate 3000F-ACDC | No general release lists this model; the vendor lists it only for a special build of FortiOS 7.0.12, which has no ML-KEM key exchange. |
| FG-3001F-ACDC | FortiGate 3001F-ACDC | No general release lists this model; the vendor lists it only for a special build of FortiOS 7.0.12, which has no ML-KEM key exchange. |
| FG-3960E-ACDC | FortiGate 3960E-ACDC | No general release lists this model; the vendor lists it only for a special build of FortiOS 6.4.8, which has no ML-KEM key exchange. |
| FGR-50G | FortiGate Rugged 50G | No general release lists this model; the vendor lists it only for a special build of FortiOS 7.4.7, which has no ML-KEM key exchange. |
| FS-108E | FortiSwitch 108E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FS-108E-FPOE | FortiSwitch 108E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FS-108E-POE | FortiSwitch 108E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FS-108F | FortiSwitch 108F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-108F-FPOE | FortiSwitch 108F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-108F-POE | FortiSwitch 108F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-110G-FPOE | FortiSwitch 110G-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-124E | FortiSwitch 124E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-124E-FPOE | FortiSwitch 124E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-124E-POE | FortiSwitch 124E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-124F | FortiSwitch 124F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-124F-FPOE | FortiSwitch 124F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-124F-POE | FortiSwitch 124F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-124G | FortiSwitch 124G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-124G-FPOE | FortiSwitch 124G-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-S124G | FortiSwitch S124G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-S124G-FPOE | FortiSwitch S124G-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-148E | FortiSwitch 148E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-148E-POE | FortiSwitch 148E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-148F | FortiSwitch 148F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-148F-FPOE | FortiSwitch 148F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-148F-POE | FortiSwitch 148F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-224D-FPOE | FortiSwitch 224D-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-224E | FortiSwitch 224E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-224E-POE | FortiSwitch 224E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-248D | FortiSwitch 248D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-248E-FPOE | FortiSwitch 248E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-248E-POE | FortiSwitch 248E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-324G | FortiSwitch 324G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-324G-FPOE | FortiSwitch 324G-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-324G-1G | FortiSwitch 324G-1G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-324G-1G-FIBER | FortiSwitch 324G-1G-FIBER | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-324G-FPOE-1G | FortiSwitch 324G-FPOE-1G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-348G | FortiSwitch 348G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-348G-FPOE | FortiSwitch 348G-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-424D | FortiSwitch 424D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-424D-FPOE | FortiSwitch 424D-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-424D-POE | FortiSwitch 424D-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-424E | FortiSwitch 424E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-424E-FIBER | FortiSwitch 424E-FIBER | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-424E-FPOE | FortiSwitch 424E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-424E-POE | FortiSwitch 424E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-M426E-FPOE | FortiSwitch M426E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-448D | FortiSwitch 448D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-448D-FPOE | FortiSwitch 448D-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-448D-POE | FortiSwitch 448D-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-448E | FortiSwitch 448E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-448E-FPOE | FortiSwitch 448E-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-448E-POE | FortiSwitch 448E-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-524D | FortiSwitch 524D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-524D-FPOE | FortiSwitch 524D-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-548D | FortiSwitch 548D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-548D-FPOE | FortiSwitch 548D-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.6.8. |
| FS-624F | FortiSwitch 624F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-624F-FPOE | FortiSwitch 624F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-648F | FortiSwitch 648F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-648F-FPOE | FortiSwitch 648F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-1024D | FortiSwitch 1024D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FS-1024E | FortiSwitch 1024E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-T1024E | FortiSwitch T1024E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-T1024F-FPOE | FortiSwitch T1024F-FPOE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-1048D | FortiSwitch 1048D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-1048E | FortiSwitch 1048E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-1048G | FortiSwitch 1048G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-2048F | FortiSwitch 2048F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-3032D | FortiSwitch 3032D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.0.12. |
| FS-3032E | FortiSwitch 3032E | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FS-3032G | FortiSwitch 3032G | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FSR-108F | FortiSwitch Rugged 108F | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FSR-112D-POE | FortiSwitch Rugged 112D-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FSR-112F-POE | FortiSwitch Rugged 112F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FSR-124D | FortiSwitch Rugged 124D | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). Not on a current branch: the FortiSwitchOS 8.0 list (https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-release-notes/784383/introduction) does not name this model; its newest listed release is FortiSwitchOS 7.4.10. |
| FSR-216F-POE | FortiSwitch Rugged 216F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
| FSR-424F-POE | FortiSwitch Rugged 424F-POE | No Fortinet page cited here names a generally available ML-KEM key exchange for FortiSwitch. Announced or in preview: FortiSwitch (FortiSwitchOS). |
