# GlobalSign

**Planned or in preview.** No generally available PQC feature, but a preview or an announced plan.

Category: Certificates.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/globalsign.csv](../data/vendors/globalsign.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Planned or in preview

### PQC test certificates (GMO GlobalSign K.K., Japan entity)

- **Other · ML-DSA, SLH-DSA**. Models: Test certs: DV SSL server, S/MIME, client, signing (organization/individual). Preview (July 4, 2025). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: none announced.
  What to do: Ask GlobalSign whether the test program is open to your account if you want to trial ML-DSA/SLH-DSA certificates in a lab; do not use for production or public trust.
  **Claim check:** News release footnote says ML-DSA is based on multivariate equations and lattice cryptography; ML-DSA (FIPS 204) is module-lattice only.
  Vendor's wording: ML-DSA; SLH-DSA (FIPS 204/205); pure PQ signatures from a hierarchical private CA; customer CSR or GlobalSign-generated key in PKCS#12; CRL only; no ACME
  Notes: Test program only, issued from a private CA so no public browser/OS trust. Request via inquiry form (GlobalSign review, then contact) = sales-contact gate at the same URL. Page says offered since May 2025; the news release says July 4, 2025. News release lists ML-DSA only; the web page adds SLH-DSA. No OCSP, no ACME. Japanese-language pages; unclear whether the program is open to US customers. No performance figures published.
  [Source, vendor announcement](https://jp.globalsign.com/pqc) · [Announcement](https://group.gmo/pdf/news/gmo_news_9575.pdf)

### Issuance platforms

- **Other · ML-DSA**. Models: GMO GlobalSign certificate issuance platforms (unnamed). Announced (December 3, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: Ask GlobalSign which issuance platform gets ML-DSA first and whether evaluation certificates are available to you.
  Vendor's wording: ML-DSA (no parameter set stated)
  Notes: Release says GMO GlobalSign is 'advancing' issuance platforms to support ML-DSA so customers can begin evaluating quantum-safe certificates. No product, date, trust level or SLH-DSA named. Also tracking two approaches: transitional X.509 with PQ algorithms, and Merkle Tree Certificates.
  [Source, vendor announcement](https://finance.yahoo.com/technology/ai/articles/gmo-globalsign-marks-30-years-100500163.html)

### Certificate Transparency / Merkle Tree Certificates

- **Other**. Models: GlobalSign CT logging (in progress); MTC demonstration environments (planned). Announced (December 3, 2026). Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: No action now; watch for GlobalSign MTC announcements and browser root-program decisions.
  Vendor's wording: MTC (IETF PLANTS draft); algorithm not stated
  Notes: Release says GlobalSign is working toward its own CT logging, which supports potential future MTC deployments, and plans expanded MTC demonstration environments. No dates.
  [Source, vendor announcement](https://finance.yahoo.com/technology/ai/articles/gmo-globalsign-marks-30-years-100500163.html)

### Publicly trusted root CA key material

- **Root of trust**. Models: GlobalSign root trusted since 2012 (sale to Cloudflare). Announced (September 29, 2026). FIPS behavior not stated. Hybrid not stated. How to get it: none announced.
  What to do: No action now; ask GlobalSign whether the root sale changes your certificate chains or support.
  Vendor's wording: not stated; Cloudflare plans MTC issuance, first certificates Q1 2027
  Notes: Cloudflare says it signed a definitive agreement to acquire publicly trusted root CA key material from GlobalSign (expected to close within about two months of Sept 29, 2026; not yet confirmed closed). Applications to Chrome, Apple, Microsoft and Mozilla root programs are pending. Post does not name the root's algorithm and does not say how existing GlobalSign customers are affected; no GlobalSign statement found. The existing root is a classical root, not a PQC root.
  [Source, third party](https://blog.cloudflare.com/cloudflare-certificate-authority/) · [KB or guide](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/?hl=en)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **SSL/TLS certificates (publicly trusted) (DV / OV / EV TLS)**: TLS Baseline Requirements v2.3.2 (effective Dec 3, 2026) section 6.1.5 permits only RSA (2048+) and ECDSA P-256/384/521; ML-DSA/SLH-DSA not permitted in publicly trusted TLS certs. Chrome (Feb 27, 2026) has no immediate plan to add traditional X.509 PQ certs to its root store and is building an MTC-only Chrome Quantum-resistant Root Store (CQRS; Phase 2 Q1 2027, Phase 3 Q3 2027). GlobalSign's Jan 8, 2024 blog said public trust needs a CA/B Forum ballot. This is an industry rule, not a GlobalSign-only limit. [Source, third party](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [Announcement](https://www.globalsign.com/en/blog/post-quantum-safe-certificates-exploring-security) · [KB or guide](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/?hl=en)
- **Code signing certificates (publicly trusted) (OV/EV Code Signing (token or HSM; Azure Key Vault HSM compatible))**: GlobalSign code signing page names no key algorithms and no PQC. Code Signing BR section 6.1.5.2 as read lists RSA, ECDSA and DSA only; no ML-DSA. Not stated by GlobalSign that it cannot get PQC; the rule blocks publicly trusted PQ code signing today. [Source, third party](https://cabforum.org/working-groups/code-signing/requirements/) · [KB or guide](https://www.globalsign.com/en/code-signing-certificate)
- **S/MIME certificates (publicly trusted) (S/MIME (mailbox, individual, organization, sponsored))**: The industry rule allows PQC in public S/MIME, unlike TLS and code signing. GlobalSign has published no public-trust PQC S/MIME product; only the private-CA test program covers S/MIME. Mail-client and root-store support for chains using ML-DSA not verified. [Source, third party](https://cabforum.org/working-groups/smime/requirements/)
- **Atlas (Digital Identity Platform / cloud CA) (Atlas)**: Atlas page and docs.globalsign.com mention no PQC, ML-DSA or crypto-agility; only a nav link to the Post Quantum Computing page. Dec 3, 2026 release says issuance platforms are being advanced toward ML-DSA but names no product or date. [Source, vendor docs](https://www.globalsign.com/en/atlas) · [Announcement](https://finance.yahoo.com/technology/ai/articles/gmo-globalsign-marks-30-years-100500163.html) · [KB or guide](https://docs.globalsign.com/)
- **Managed PKI (Managed PKI (Atlas-based))**: Page has only a nav link to Post Quantum Computing; no PQC feature. The Japan test program is separate and described as a private CA hierarchy. [Source, vendor docs](https://www.globalsign.com/en/managed-pki)
- **Atlas Discovery (Atlas Discovery (certificate inventory/scan))**: PQC page lists discovery/inventory, ACME and auto-enrollment as general crypto-agility steps; it does not say Atlas Discovery reports PQC algorithms. Not verified. [Source, vendor docs](https://globalsign.com/en/post-quantum-computing) · [KB or guide](https://www.globalsign.com/en/atlas)
- **Certificate Lifecycle Management (Certificate Automation Manager (CAM); LifeCycleX by GMO; TLS Connect by GMO)**: Dec 3, 2026 release (Yahoo Finance copy of the Business Wire release; the Business Wire page could not be opened, so it is not recorded) says CLM tools are 'increasingly viewed as a prerequisite for PQC readiness'. It does not say these products issue or manage PQC certificates. The CAM product page (/en/certificate-automation-manager) gives a page-not-found error. Claim check: GlobalSign's release says CLM tools are 'increasingly viewed as a prerequisite for PQC readiness'; it does not say these products issue or manage PQC certificates. [Source, vendor announcement](https://finance.yahoo.com/technology/ai/articles/gmo-globalsign-marks-30-years-100500163.html)
- **ACME (certificate automation) (GlobalSign ACME)**: Japan PQC test program page and news release state ACME is not supported for the PQC test certificates. GlobalSign's Jan 2024 blog says ACME clients (acme.sh, certbot, lego) will need updates for PQ key types. Production ACME has no PQC statement. [Source, vendor docs](https://jp.globalsign.com/pqc) · [Announcement](https://group.gmo/pdf/news/gmo_news_9575.pdf) · [KB or guide](https://www.globalsign.com/en/blog/post-quantum-safe-certificates-exploring-security)
- **IoT PKI (IoT Edge Enroll (RA option, EST); IoT CA Direct)**: Page mentions EST, REST APIs, CRL/OCSP; no PQC or algorithm list except a nav link to the PQC page. GlobalSign's Jan 2024 blog warns larger PQ keys/signatures may matter more for small IoT devices. [Source, vendor docs](https://globalsign.com/en/iot-edge-enroll) · [KB or guide](https://www.globalsign.com/en/blog/post-quantum-safe-certificates-exploring-security)
- **Hybrid / composite certificates (Hybrid (classical + PQ) X.509)**: Jan 8, 2024 blog says hybrid (dual-signed) certificates were planned to ease transition but focus has shifted to pure PQ-safe certificates based wholly on Dilithium/ML-DSA. No hybrid or composite (ML-DSA with RSA/ECDSA) product found. Blog predates FIPS 204 final naming. [Source, vendor docs](https://www.globalsign.com/en/blog/post-quantum-safe-certificates-exploring-security)
- **PQ-safe example certificates (GlobalSign research) (PQC page example Root/Intermediate (dilithium3); GitHub globalsign/example-pq-safe-x509)**: Educational examples built with the Open Quantum Safe provider; not a product or a trusted CA. Examples will not parse in standard OpenSSL. Page says OCSP and CRL will need PQ-safe updates; gives no timeline. Page does not mention SLH-DSA, hybrid or composite. Key exchange: not post-quantum ready. Claim check: GlobalSign's post-quantum computing page says "Currently dilithium3 is used for the Root and the Intermediate CA" and "Once finalized, it is likely to be known as ML-DSA-65 once FIPS 203." FIPS 204 defines ML-DSA; FIPS 203 defines ML-KEM. [Source, vendor docs](https://globalsign.com/en/post-quantum-computing) · [Announcement](https://www.globalsign.com/en/blog/post-quantum-safe-certificates-exploring-security)
