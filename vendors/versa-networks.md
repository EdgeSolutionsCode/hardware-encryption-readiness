# Versa Networks

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Network security, Networking.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/versa-networks.csv](../data/vendors/versa-networks.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Versa Operating System (VOS) / VersaONE Universal SASE (SD-WAN, SSE gateways, NGFW)

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM**. Models: All VOS platforms (see appliance rows). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Ask Versa support which VOS release first carries ML-KEM IPsec (release notes are behind a login), upgrade to it, and confirm IDs 35/37 appear in IKE\_SA\_INIT on your tunnels.
  **Claim check:** Blog says all platforms run ML-KEM 'without functional limitation' yet lists only about 30 models and never names a VOS version; the ECDH+ML-KEM design is Versa-specific key distribution, not shown to follow RFC 9370 interop.
  Vendor's wording: Hybrid: ECDH (ECP group 19) plus ML-KEM-512 (IANA ID 35) or ML-KEM-1024 (IANA ID 37) as additional key exchange (ADDKE); AES-256-GCM data encryption. ML-KEM-768 not offered.
  Notes: Versa's wording: ECDH + ML-KEM512/ML-KEM1024 hybrid, re-keys keep the same PQC algorithms (no downgrade). ML-KEM public keys are distributed by the controller over BGP SAFI; the blog never cites RFC 9370 or IKE\_INTERMEDIATE, so interoperability with other vendors' IKEv2 ML-KEM is unconfirmed. Blog says full CNSA 2.0 compliance needs ECDH retired in favor of ML-KEM alone (not yet offered). Lattice-only: no hash-based or code-based KEM offered. No published throughput numbers. First VOS release with the feature is not stated publicly.
  [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/) · [Announcement](https://versa-networks.com/solutions/get-quantum-sase/)

### Versa CSG / VEP / XR / R-series appliances running VOS

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM**. Models: CSG150, CSG350/355, CSG365, CSG620h, CSG730, CSG750, CSG770/770R, CSG780R, CSG1300, VEP1420, VEP1425, VEP1444, VEP1485; Versa 'Standard' tier: ML-KEM runs without hardware acceleration. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: If your model is in this list, upgrade VOS to a release that includes ML-KEM IPsec (ask Versa for the release number) and enable the hybrid IKE setting; no hardware swap is needed per Versa.
  **Claim check:** Blog also says PQC 'is not gated on hardware generation' for the 'full appliance, hub and gateway portfolio', but the model list is finite; any model not printed in the table is unconfirmed.
  Vendor's wording: Hybrid: ECDH (ECP group 19) plus ML-KEM-512 (IANA ID 35) or ML-KEM-1024 (IANA ID 37) as additional key exchange (ADDKE); AES-256-GCM data encryption. ML-KEM-768 not offered.
  Notes: Versa lists these as running ML-KEM on existing hardware; 'Standard' means no ML-KEM acceleration, so expect a software performance cost (Versa publishes no figure). Source table is the blog's 'Hardware Support for PQC' section.
  [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)
- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM**. Models: CSG450, CSG470; Versa 'Accelerated' tier. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: If your model is in this list, upgrade VOS to a release that includes ML-KEM IPsec (ask Versa for the release number) and enable the hybrid IKE setting; no hardware swap is needed per Versa.
  **Claim check:** Blog also says PQC 'is not gated on hardware generation' for the 'full appliance, hub and gateway portfolio', but the model list is finite; any model not printed in the table is unconfirmed.
  Vendor's wording: Hybrid: ECDH (ECP group 19) plus ML-KEM-512 (IANA ID 35) or ML-KEM-1024 (IANA ID 37) as additional key exchange (ADDKE); AES-256-GCM data encryption. ML-KEM-768 not offered.
  Notes: Versa lists these under 'Accelerated'; the page does not say what is accelerated or whether acceleration applies to ML-KEM itself. Source table is the blog's 'Hardware Support for PQC' section.
  [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)
- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024, hybrid-ML-KEM**. Models: CSG1500, VEP-4600-V910/V930, CSG2500, XR5610-V920/V950, CSG5000, R7515-V2800, CSG5200/5250, R7615-V2900; Versa 'Full Hardware Acceleration' tier. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. How to get it: software update.
  What to do: If your model is in this list, upgrade VOS to a release that includes ML-KEM IPsec (ask Versa for the release number) and enable the hybrid IKE setting; no hardware swap is needed per Versa.
  **Claim check:** Blog also says PQC 'is not gated on hardware generation' for the 'full appliance, hub and gateway portfolio', but the model list is finite; any model not printed in the table is unconfirmed.
  Vendor's wording: Hybrid: ECDH (ECP group 19) plus ML-KEM-512 (IANA ID 35) or ML-KEM-1024 (IANA ID 37) as additional key exchange (ADDKE); AES-256-GCM data encryption. ML-KEM-768 not offered.
  Notes: Versa lists these under 'Full Hardware Acceleration'; whether ML-KEM itself is offloaded is not stated, only that these 'deliver the best performance'. Source table is the blog's 'Hardware Support for PQC' section.
  [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)

### VOS TLS proxy / TLS decryption (Versa Secure Internet Access, NGFW)

- **TLS · hybrid-ML-KEM**. Models: Versa Secure Internet Access Professional tier. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. How to get it: software update.
  What to do: Ask Versa which VOS release decrypts TLS 1.3 ML-KEM and whether the proxy-to-server leg is post-quantum before relying on it.
  **Claim check:** Datasheet lists TLS 1.3 ML-KEM decryption as supported while the later June 2026 blog says TLS proxy PQC is still in progress; treat availability as unconfirmed.
  Vendor's wording: TLS 1.3 ML-KEM (hybrid group names not stated)
  Notes: Datasheet (PDF created May 19, 2026) lists 'TLS decryption: TLS 1.2, TLS 1.3 ECC, TLS 1.3 ML-KEM, ECH, WebSockets'. It does not say which sessions get ML-KEM (client-to-proxy only, or proxy-to-server too) or which VOS version. The June 23, 2026 blog says TLS forward and reverse proxy PQC is 'in progress', which conflicts.
  [Source, vendor docs](https://versa-networks.com/documents/datasheets/versa-secure-access-fabric.pdf)

## Planned or in preview

### VOS IKEv2 / IPsec authentication and certificates

- **Other · ML-KEM, ML-DSA, SLH-DSA**. Models: VOS (all platforms). Announced (target 2030 (CNSA 2.0)). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: Plan for a later software update for PQ signatures; ask Versa for the dated roadmap.
  Vendor's wording: Roadmap: digital signatures from ECDSA to ML-DSA or SLH-DSA by 2030; ECDH to be retired in favor of ML-KEM alone
  Notes: Blog: 'Versa's roadmap is structured to meet that timeline.' No release or date for PQ signatures or pure ML-KEM is given. Shipping hybrid mode is the only PQC feature found.
  [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Versa CSG / VEP appliances not in Versa's published ML-KEM table (including older or retired models) (Any CSG-series, VEP or white-box model not printed in the PQC hardware table)**: Versa's public hardware docs (CSG150/300/700/1000/2500 series pages) name the same models as the table; no public page lists a model as unsupported for ML-KEM and no public hardware end-of-life notice was found. Claim check: Vendor claims no functional limitation across the whole portfolio but publishes no not-supported list, so exclusions cannot be checked from public pages. [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)
- **Versa CSG hardware and VOS end-of-life notices (CSG-series hardware EOL/EOS, VOS release EOL/EOS dates)**: Versa's EOL/EOS table for Director, Analytics and VOS sits on its support portal sign-in (ServiceNow login redirect); not opened beyond the gate. A public community thread on CSG hardware EOL exists but would not open here. [Source, customer support portal](https://support.versa-networks.com/support/solutions/articles/23000021735-eol-eos)
- **Versa release notes (VOS 22.1.x, 23.x, 24.x, Director, Concerto, Analytics) (VOS 22.1.x, 23.x, 24.x release notes)**: docs.versa-networks.com release-notes pages redirect to the Versa SSO sign-in page (a Sign up form is shown; not tried). Public docs pages for IPsec profiles, IKE troubleshooting and SSL VPN profiles contain no ML-KEM, Kyber or quantum text. The only public release notes are Versa Titan. [Source, customer support portal](https://docs.versa-networks.com/Special:AuthenticationProviders)
- **Versa software lifecycle (VOS, Director, Analytics, Concerto, Titan) (Releases past end-of-life (any 21.x, 22.1.x, 23.x, 24.x release that reaches EOL))**: Older release: the product can update in place to a release with PQC. Policy: major releases reach EOL 2 years after GA, minor releases 3 years; EOL lasts 1 year; at EOL Versa 'no longer provides new features, enhancements, bug fixes, service releases'. Policy does not name PQC; the inference that EOL releases will not get ML-KEM is ours. Policy excludes the Versa SASE client. [Source, vendor docs](https://docs.versa-networks.com/Release_Notes/Release_Notes_for_Secure_SD-WAN/Software_Release_Lifecycle/Versa_Networks_Software_Release_Lifecycle_and_End-of-Life_Policy)
- **VOS TLS proxy / TLS decryption (X25519Kyber768 handling) (VOS TLS proxy)**: Versa blog (published March 12, 2025, modified November 5, 2026): if the server accepts X25519Kyber768 and decryption is off, VOS forwards the session untouched; if decryption is on and Versa 'does not yet support decryption for this hybrid key exchange', VOS negotiates a non-Kyber cipher. So decrypted sessions are not post-quantum; undecrypted ones are only as strong as the client and server. Key exchange: not post-quantum ready. Claim check: Page says Versa is 'integrating X25519Kyber768 ... ensuring organizations remain quantum-secure', but its own scenarios show decrypted sessions fall back to non-Kyber ciphers. [Source, vendor announcement](https://versa-networks.com/blog/post-quantum-cryptography-pqc-and-versa-future-proofing-enterprise-security-against-quantum-threats/)
- **Versa Secure Access client / ZTNA (remote users) (Versa Secure Access client, ZTNA sessions)**: Blog lists 'ZTNA sessions connecting remote users to private applications' as covered by platform PQC but gives no protocol, client version or VOS release, and says to contact the Versa account team for 'client-to-gateway TLS' results. Lifecycle policy excludes the SASE client, so no client EOL data. Claim check: Blog lists ZTNA sessions as covered by PQC but offers no client-side evidence and defers client-to-gateway TLS to the account team. [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)
- **Versa Director / Concerto / Analytics (management plane) (Versa Director, Concerto, Analytics)**: Blog mentions that 'Controller, Director, and branch appliances exchange PQC key material' in sovereign deployments and that branch-to-controller IPsec uses ECDH+ML-KEM, but no page covers PQC for Director, Concerto or Analytics web, API or southbound TLS/SSH. [Source, vendor announcement](https://versa-networks.com/blog/operationalizing-post-quantum-cryptography-in-sase-and-sd-wan/)
- **VOS FIPS 140-3 cryptographic module (Versa Operating System (VOS) Cryptographic Module based on the OpenSSL FIPS Provider)**: NIST CMVP certificate #5161, FIPS 140-3, overall Level 1, software, Active, sunset 3/10/2030, initial validation 2/13/2026 (Lightship Security), vendor Versa Networks, Inc. The earlier FIPS 140-2 Controller (#4380) and Branch (#4379) certificates are Historical. Whether VOS ML-KEM IPsec runs inside the validated boundary or in FIPS mode is not stated. Claim check: Versa's quantum page lists "FIPS 203 ML-KEM" next to "Versa maintains FIPS 140-3 and NIAP validation". The approved algorithm list of the validated module (CMVP certificate #5161, linked here) has no ML-KEM entry. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5161)
