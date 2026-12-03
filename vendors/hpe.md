# HPE

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Servers, Networking, Storage. Scope: HPE servers, storage and HPE Aruba Networking. Junos and other Juniper Networks products are under Juniper Networks.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/hpe.csv](../data/vendors/hpe.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### HPE ProLiant servers (iLO 7)

- **Root of trust · ML-DSA, LMS**. Models: HPE ProLiant Compute Gen12 servers with iLO 7 (not the four Gen12 platforms that ship iLO 6: DL320 Gen12-SP, DL340 Gen12-SP, DL380a Gen12, DL384 ProLiant Compute Gen12); Gen12. From unknown. Default not stated. Waiting on FIPS validation. PQC only, no classical algorithm. How to get it: not stated.
  What to do: Confirm your ProLiant Gen12 server ships iLO 7 (not the four Gen12 models listed with iLO 6 in the HPE iLO QuickSpecs); HPE states LMS-signed firmware updates for iLO, BIOS and CPLD on iLO 7.
  **Claim check:** HPE calls these servers the 'first server with quantum computing-resistant readiness'; the sourced feature is firmware signing only, and no post-quantum key exchange for management or network traffic is documented.
  Vendor's wording: LMS (iLO, BIOS and CPLD firmware updates, per HPE QuickSpecs); ML-DSA for remaining firmware layers (Techzine only)
  Notes: HPE iLO QuickSpecs (V42, October 19, 2026) lists under iLO 7 standard features 'CNSA 2.0-aligned NIST-approved LMS algorithm ensuring PQC-ready firmware updates (iLO, BIOS, and CPLD)'. QuickSpecs maps Gen12 to iLO 7 except DL320 Gen12-SP, DL340 Gen12-SP, DL380a Gen12 and DL384 ProLiant Compute Gen12, which it maps to iLO 6. ML-DSA for the rest of the firmware comes only from Techzine (July 3, 2026). HPE February 12, 2025 release calls iLO 7 servers 'the first server with quantum computing-resistant readiness'. An HPE-commissioned analyst note (Moor Insights, November 4, 2026) says the Gen12 TPM and its certificates are not post-quantum. iLO 7 FIPS 140-3 modules are on the NIST in-process list (listed 6/5/2025), not validated. The QuickSpecs footnote says the FIPS 140-3 Level 3 certification is not yet obtained. No iLO 7 firmware version for LMS stated.
  [Source, vendor docs](https://support.hpe.com/hpesc/public/api/document/c04154343) · [Announcement](https://www.nasdaq.com/press-release/hpe-introduces-next-generation-proliant-servers-engineered-advanced-security-ai)
- **Management plane · ML-DSA-87**. Models: HPE ProLiant Compute Gen12 servers with iLO 7 (not the four Gen12 platforms that ship iLO 6: DL320 Gen12-SP, DL340 Gen12-SP, DL380a Gen12, DL384 ProLiant Compute Gen12); Gen12. From iLO 7 v1.22.00. Default not stated. Waiting on FIPS validation. PQC only, no classical algorithm. Key exchange not stated. How to get it: firmware update.
  What to do: Update iLO 7 firmware to v1.22.00 or later, then read the HpeHttpsCert AllowedKeyTypes and PQCEnable properties over Redfish to see whether ML-DSA-87 is offered on your server.
  **Claim check:** The PQCEnable flag and ML-DSA-87 certificate type cover iLO's TLS certificate (authentication); no source read states an ML-KEM or other post-quantum key exchange for iLO sessions, so do not assume post-quantum session keys.
  Vendor's wording: ML-DSA-87 (HTTPS certificate key type, listed in AllowedKeyTypes)
  Notes: iLO 7 Redfish changelog v1.22.00: HpeHttpsCert AllowedKeyTypes lists RSA, ECDSA and MLDSA; Manager and HpeiLOGUIService schemas gain a PQCEnable feature flag. The v1.22 resource definitions describe MLDSA as 'TLS certificate uses ML-DSA-87' but list only RSA and ECDSA as KeyType values, and give no default for PQCEnable. HPE's March 24, 2026 release says new PQC standards in iLO 7 'will be available in summer 2026'; the changelog has no dates, so the link between that statement and v1.22.00 is not confirmed. iLO 7 FIPS 140-3 module is on the NIST in-process list, not validated.
  [Source, vendor docs](https://servermanagementportal.ext.hpe.com/docs/redfishservices/ilos/ilo7/ilo7_changelog) · [Announcement](https://www.nasdaq.com/press-release/hpe-introduces-sweeping-security-advancements-secure-ai-adoption-and-strengthen) · [KB or guide](https://servermanagementportal.ext.hpe.com/docs/redfishservices/ilos/ilo7/ilo7_122/ilo7_hpe_resourcedefns122)
- **Root of trust · ML-DSA**. Models: HPE ProLiant Compute Gen12 servers with iLO 7 (not the four Gen12 platforms that ship iLO 6: DL320 Gen12-SP, DL340 Gen12-SP, DL380a Gen12, DL384 ProLiant Compute Gen12); Gen12. From iLO 7 v1.22.00 (BMC certificates); v1.25.00 (system certificates). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: firmware update.
  What to do: Update iLO 7 firmware to v1.25.00 or later and check the Redfish SecurityService for the ML-DSA LDevID and LAK certificate collections.
  Vendor's wording: ML-DSA (BMCHPELDevIDMLDSA, BMCLAKMLDSA, SystemLAKMLDSA, SystemLDevIDMLDSA certificate collections)
  Notes: Redfish changelog adds ML-DSA certificate collections for device identity and attestation keys: BMC ones in v1.22.00, system ones in v1.25.00 (SystemLAKMLDSACert, SystemLDevIDMLDSA). ML-DSA parameter set for these not stated. No release dates in changelog. The kb\_url changelog lists the Redfish URIs to check.
  [Source, vendor docs](https://servermanagementportal.ext.hpe.com/docs/redfishservices/ilos/ilo7/ilo7_changelog)

### HPE Aruba Networking ClearPass

- **TLS**. Models: ClearPass Policy Manager. From 6.14.0. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: software update.
  What to do: Upgrade ClearPass Policy Manager to 6.14.0 or later and read the 6.14 release notes for the HTTPS PQC settings; the announcement does not name the algorithms.
  **Claim check:** Says ClearPass is 'PQC ready' for HTTPS but names no algorithm or key-exchange group, and says other protocols come later in the 6.14 lifetime, so do not assume ML-KEM TLS.
  Vendor's wording: unknown (announcement does not name algorithms)
  Notes: HPE community release post (May 29, 2026): ClearPass is 'now Post-Quantum Cryptography (PQC) ready' and 'allows the use of new cryptographic functionality today in HTTPS', with other protocols to be enabled during the 6.14 release lifetime. EAP-TLS with TLS 1.3 and TPM/HSM key protection also listed. Official 6.14 release notes returned HTTP 403, so algorithms, groups, defaults and appliance support are unconfirmed. A community member quotes the 6.14 notes as saying C2000 and C3000 appliances cannot be upgraded to 6.14.0; not confirmed from an HPE-hosted page, so not recorded as unsupported.
  [Source, vendor announcement](https://community.networking.hpe.com/discussion/clearpass-policy-manager-614-release-announcements)

## Planned or in preview

### HPE ProLiant servers (iLO 8)

- **Root of trust · ML-DSA**. Models: HPE ProLiant DL525 Gen13; HPE ProLiant DL585a Gen13; HPE ProLiant XD245; HPE ProLiant XD285; Gen13. Announced (October 7, 2026). Default not stated. Waiting on FIPS validation. Hybrid not stated. How to get it: new hardware needed.
  What to do: Gen13 servers with iLO 8 are the announced HPE path for expanded PQC readiness; check ship dates for your model (DL525 Gen13, DL585a Gen13, XD245, XD285) with HPE.
  **Claim check:** HPE says iLO 8 has 'post-quantum readiness' that 'extends beyond firmware' and protects server communication paths but names no algorithm, so key exchange is unconfirmed; shipping is announced for late 2026 to 2027.
  Vendor's wording: Not named in HPE release; HPE-commissioned analyst note (Moor Insights, November 4, 2026) reports ML-DSA silicon root of trust, PQC TPM and ML-DSA identity certificates
  Notes: HPE release (October 7, 2026, Business Wire copy) says iLO 8 provides 'post-quantum readiness' and 'Expanded post-quantum cryptography (PQC) readiness, first in the industry'. DL525 Gen13 later in 2026, DL585a Gen13 early 2027, XD245 and XD285 in 2027. QuickSpecs V42 maps Gen13 to iLO 8 but gives no PQC detail. iLO 8 FIPS 140-3 modules listed on the NIST in-process list 10/22/2026. Algorithm detail rests on the sponsored analyst note, not an HPE document I could open.
  [Source, third party](https://finance.yahoo.com/technology/ai/articles/hpe-accelerates-enterprise-ai-innovation-130000488.html)

## Can't be upgraded

- **HPE ProLiant servers (iLO 8) (HPE ProLiant DL525 Gen13; HPE ProLiant DL585a Gen13; HPE ProLiant XD245; HPE ProLiant XD285; Gen13)**: Root of trust needs this hardware; installed older hardware will not get it. Gen13 servers with iLO 8 are the announced HPE path for expanded PQC readiness; check ship dates for your model (DL525 Gen13, DL585a Gen13, XD245, XD285) with HPE. Claim check: HPE says iLO 8 has 'post-quantum readiness' that 'extends beyond firmware' and protects server communication paths but names no algorithm, so key exchange is unconfirmed; shipping is announced for late 2026 to 2027. [Source, third party](https://finance.yahoo.com/technology/ai/articles/hpe-accelerates-enterprise-ai-innovation-130000488.html)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **HPE ProLiant servers (iLO 6) (DL320 Gen12-SP, DL340 Gen12-SP, DL380a Gen12, DL384 ProLiant Compute Gen12; Gen12 (iLO 6))**: HPE iLO QuickSpecs (V42) maps these four Gen12 platforms to iLO 6, not iLO 7. The LMS firmware-update bullet is listed in the iLO 7 section only. HPE does not say whether these models get LMS or any other PQC feature, so this is not recorded as unsupported. [Source, vendor docs](https://support.hpe.com/hpesc/public/api/document/c04154343)
- **HPE ProLiant servers (iLO 6) (HPE ProLiant Gen11 servers (iLO 6); Gen11)**: No HPE PQC statement found for Gen11 or iLO 6. QuickSpecs maps Gen11 to iLO 6 and lists the LMS bullet only under iLO 7; HPE does not state that Gen11 cannot get it. Existing iLO 5 and iLO 6 CMVP certificate is a classical validation. [Source, vendor docs](https://support.hpe.com/hpesc/public/api/document/c04154343)
- **HPE Alletra storage (HPE Alletra Storage MP)**: Searched for Alletra post-quantum, TLS and data-at-rest statements; none found. HPE PQC pages and press coverage name servers and networking only. Alletra product documentation was not fetched directly; absence is based on search results only.
- **HPE Alletra storage (HPE Alletra 6000)**: Searched for Alletra post-quantum, TLS and data-at-rest statements; none found. HPE PQC pages and press coverage name servers and networking only. Alletra product documentation was not fetched directly; absence is based on search results only.
- **HPE Alletra storage (HPE Alletra 9000)**: Searched for Alletra post-quantum, TLS and data-at-rest statements; none found. HPE PQC pages and press coverage name servers and networking only. Alletra product documentation was not fetched directly; absence is based on search results only.
- **HPE Aruba Networking CX switches (AOS-CX) (HPE Aruba Networking CX switch series (AOS-CX))**: No PQC statement found for AOS-CX. Aruba AOS-CX Cryptographic Module KAS (CAVP A1301, validated April 20, 2021) lists only ECC and FFC key agreement. No AOS-CX module on the NIST in-process list. AOS-CX 10.17 release notes were not fetchable (HTTP 403) and a December 2025 community thread says CX notes were not yet posted. [Source, third party](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/details?product=13782)
- **HPE Aruba Networking access points (HPE Aruba Networking access points (AOS 10 / AOS 8))**: No PQC statement found for Aruba access points. NIST in-process list shows a FIPS 140-3 entry for AP-570, AP-670, AP-730, AP-750 and AP-605R with AOS FIPS firmware (listed 10/29/2024); no PQC algorithm named. [Source, third party](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/modules-in-process/IUT-List)
- **HPE Aruba Networking Central (HPE Aruba Networking Central (cloud and on-premises))**: Searches for Central PQC support returned nothing. Central release notes pages were not fetched (HTTP 403 on arubanetworking.hpe.com).
