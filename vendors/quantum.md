# Quantum

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Storage.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/quantum.csv](../data/vendors/quantum.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### Quantum storage portfolio (products not named)

- **Other**. Announced (October 28, 2025). Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. How to get it: not stated.
  What to do: No public PQC support or ship date; ask Quantum which products and releases will get post-quantum encryption, and do not assume any Quantum product has it today.
  **Claim check:** Release says "post-quantum-ready AI infrastructure" and "post-quantum secure" but names no key-exchange algorithm or Quantum product, and it announces an MOU with demos planned for 2026, so nothing is available to deploy.
  Notes: Memorandum of understanding (MOU) with Entanglement, Inc. (press release dated October 28, 2025) to integrate post-quantum encryption into Quantum's storage solutions. No product, algorithm, version or standard is named. Demonstrations and integrated post-quantum encryption capabilities are planned for 2026; no 2026 demo or release announcement was found as of the checked date. Entanglement describes itself as a quantum-inspired AI and advanced-computing company; the release gives no technical detail on its encryption.
  [Source, vendor announcement](https://investors.quantum.com/news-events/press-releases/detail/240/quantum-and-entanglement-forge-strategic-partnership-to)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Scalar tape libraries (Scalar i3, i6, i6H)**: Release notes for 350G.GS131 (June 2026) say browsers or applications connecting over https must support TLS v1.2 or higher. No post-quantum or hybrid key exchange is mentioned. Release notes list a Tenable Nessus scan but no crypto changes. [Source, vendor docs](https://downloads.quantum.com/firmware/i3-i6/350G/6-68531-46_RevA_Scalar_i3_i6_i6H_350G.GS131_Release_Notes.pdf)
- **Scalar tape libraries (Scalar i3, i6, i6H)**: Release notes default-settings table lists Network Connectivity / SSH as Disabled. No post-quantum SSH key exchange or host-key algorithm is mentioned. [Source, vendor docs](https://downloads.quantum.com/firmware/i3-i6/350G/6-68531-46_RevA_Scalar_i3_i6_i6H_350G.GS131_Release_Notes.pdf)
- **Scalar tape libraries (Scalar i7 RAPTOR)**: Release notes for 140Q.GS087 (June 2026) say https clients must support TLS v1.2 or higher, and SSH is disabled by default. No post-quantum algorithms are mentioned. [Source, vendor docs](https://downloads.quantum.com/firmware/Scalari7RAPTOR/140Q/6-69154-07_Rev%20B_Scalar_i7_RAPTOR_140Q.GS087_Release_Notes.pdf)
- **Scalar tape libraries (LTO drive encryption) (Scalar i3)**: Product page cites AES-256 data encryption and the Scalar Security Framework. It does not mention post-quantum or quantum-safe features. The Scalar Security Framework document itself was not located publicly. Release notes list FIPS variants of LTO drive firmware, which is a drive firmware label and not a PQC statement. [Source, vendor docs](https://www.quantum.com/en/products/tape-storage/scalar-i3/)
- **ActiveScale object storage (ActiveScale Software 7.3.1)**: ActiveScale 7.3.1 release notes (July 2026) are a maintenance release: bug fixes, hardware flexibility for X200, and a local-privilege-escalation CVE mitigation. No TLS, cipher or post-quantum changes are listed. [Source, vendor docs](https://qsupport.quantum.com/kb/flare/Content/ActiveScale/PDFs/6-68852_ActiveScale_Software_Release_Notes.pdf)
- **ActiveScale object storage (Quantum Corporation Cryptographic Module (FIPS 140-3 certificate 5181))**: NIST CMVP certificate 5181: FIPS 140-3 Level 1, software module, validated March 11, 2026, sunset August 26, 2029. Security policy says it is used by supported Quantum products including ActiveScale, for data in flight and data at rest. Approved algorithm list includes AES, SHA-2/3, ECDSA, EdDSA, RSA, TLS 1.2 and 1.3 KDFs and SSH KDF. No ML-KEM, ML-DSA or SLH-DSA is listed. The module is a software module (multi-chip standalone). Which ActiveScale software release ships this module version was not stated. A validation certificate that lists no PQC algorithm does not prove the product lacks PQC key exchange, so key exchange is unknown. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5181) · [KB or guide](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5181.pdf)
- **DXi backup appliances (DXi4800, DXi9000/9100/9200, DXi T10, DXi V5000)**: DXi 5.3.1 release notes (April 2026) list replication tuning, QXS monitoring and a CVE mitigation. No TLS, FIPS or post-quantum content found. [Source, vendor docs](https://downloads.quantum.com/firmware/Dxi4800/5.3.1/6-69119-09_RevA_DXi_ReleaseNotes_5.3.1.pdf)
- **Myriad all-flash file and object storage (Myriad)**: Product page has no encryption, TLS or FIPS detail. Its only post-quantum mention is a news headline about the Entanglement partnership. Datasheet security section was not reviewed. Claim check: Product page shows only a news headline with the words "Post-Quantum Security" and describes no post-quantum capability in Myriad. [Source, vendor docs](https://quantum.com/myriad)
- **StorNext file system / Xcellis (StorNext 7.2.6)**: StorNext 7.2.6 release notes (August 2026) mention an SSH authentication fix on Xcellis appliances and no post-quantum, TLS or FIPS changes. The StorNext product page has no post-quantum content beyond the partnership headline. Claim check: Product page shows only a news headline with the words "Post-Quantum Security" and describes no post-quantum capability in StorNext. [Source, vendor docs](https://qsupport.quantum.com/kb/flare/Content/stornext/SNS_DocSite/PDFs/../../SNS_PDFs/726_Release_Notes.pdf)
- **H-series appliances (H-series)**: No H-series release notes, security guide or post-quantum statement found in public sources.
