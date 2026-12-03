# AppViewX

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Certificates.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/appviewx.csv](../data/vendors/appviewx.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### AVX ONE PKI (PKIaaS)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87, Dilithium**. Models: PKIaaS Native CA (SaaS). From AVX ONE 2026.1.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Create a PQC Ready CA on a PKIaaS Native CA account (Crypto Model = PQC); do not rely on it for key exchange, since the vendor ships no ML-KEM.
  **Claim check:** April 2025 press release lists FIPS 203 (ML-KEM) among algorithms the PKI issues; vendor docs show only signature schemes (ML-DSA, SLH-DSA/SPHINCSPLUS, FALCON) and no ML-KEM.
  Vendor's wording: ML-DSA (printed DILITHIUM; PQC key types MLDSA44, MLDSA65, MLDSA87); PQC-only CA and end-entity X.509 certificates
  Notes: PQC Ready CA option appears only when the CA account uses AppViewX PKIaaS Native CA. Crypto Model choices: Classical, PQC, Composite. Template required. Intro page lists DILITHIUM (ML-DSA) key sizes 10496/15616/20736 with SHAKE256. Signature algorithm only: no key exchange. No published performance figures found. Docs say HSM option not supported for PQC/Composite models. Earliest version covered by the docs checked is 2026.1.0 (also 2026.2.0); vendor says available since April 2025, earliest version unconfirmed.
  [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/create_root_ca.html) · [Announcement](https://www.appviewx.com/news/appviewx-post-quantum-readiness-tools-help-enterprises-future-proof-devops-and-secops-against-new-cryptographic-threats/)
- **Other · SLH-DSA, SPHINCS+**. Models: PKIaaS Native CA (SaaS). From AVX ONE 2026.1.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: If lattice-based ML-DSA is a concern, test a SPHINCSPLUS (SLH-DSA) CA in the PKI Native CA; expect larger signatures (SLH-DSA-SHA2-128s signature 7,856 B per vendor guide).
  Vendor's wording: SLH-DSA (printed SPHINCSPLUS / SPHINCS PLUS; SHAKE256, HARAKA256 or SHA256)
  Notes: Docs use the name SPHINCSPLUS, not SLH-DSA; AppViewX code-signing guide labels it SLH-DSA (FIPS 205). Intro page mislabels SPHINCS+ as lattice-based in one section but calls it hash-based elsewhere. Only available as PQC-only CA (not in composite options listed). Hash-based, so it is the non-lattice option if lattice schemes are in doubt. Earliest version covered by the docs checked is 2026.1.0 (also 2026.2.0); earlier releases not confirmed.
  [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/create_root_ca.html) · [Announcement](https://www.appviewx.com/blogs/post-quantum-code-signing-guide/) · [KB or guide](https://docs.appviewx.com/2026.2.0/oxy_ex/intro_latest.html)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: PKIaaS Native CA, hybrid composite certificates (SaaS). From AVX ONE 2026.2.0. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Use composite certificates only where clients can validate them; plan for SPHINCSPLUS or reissue if ML-DSA is weakened.
  **Claim check:** PKI Consortium matrix (archived, entry last updated 2025-04-21) said composite signatures were only under evaluation; vendor now states GA.
  Vendor's wording: Composite: ML-DSA (MLDSA44/65/87) paired with RSA or ECDSA; example MLDSA44-RSA2048-PSS-SHA256
  Notes: Root, intermediate and end-entity certificates. Composite CA needs Crypto Model = Composite on a Native CA. Classical component: bit length 2048/4096, SHA256/SHA384, PSS or PKCS1. Docs state HSM option not supported for PQC and Composite models. Composite pairs ML-DSA only, so a lattice break leaves only the classical half as protection. Summer 2026 release; 2026.2.0 released June 10, 2026 per vendor EoL table, release-to-version mapping inferred.
  [Source, vendor docs](https://www.appviewx.com/news/appviewx-arms-enterprise-clm-teams-for-post-quantum-migration-and-ai-adoption-in-latest-product-release/) · [KB or guide](https://docs.appviewx.com/2026.2.0/oxy_ex/create_root_ca.html)

### AVX ONE PQC Test Center

- **Other · ML-DSA, SLH-DSA**. Models: Hosted PQC test PKI. From n/a. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: not stated.
  What to do: Use it to test whether your servers, apps and devices validate ML-DSA or SLH-DSA certificates.
  Vendor's wording: PQC-ready test certificates (blog says ML-DSA or SLH-DSA signed)
  Notes: Page offers a hosted Quantum-Safe PKI and intermediate CA for compatibility testing; Login and Sign-up links lead to /signup. Page does not state price or algorithm list. 'Free' comes from AppViewX blog text. Announcement date from search listing; the 2024 press page was not opened. The Test Center page is public; using the service needs a free sign-up.
  [Source, vendor docs](https://pqc-test-center.appviewx.com/) · [KB or guide](https://www.appviewx.com/blogs/pqc-readiness-for-pki/)

## Planned or in preview

### AVX ONE PKI (PKIaaS)

- **Other · FN-DSA, Falcon**. Models: PKIaaS Native CA (SaaS). From AVX ONE 2026.1.0. Preview (April 23, 2025). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Treat FALCON as beta; use ML-DSA or SPHINCSPLUS for production test CAs.
  **Claim check:** The press release describes FIPS 206 (FALCON) issuance as part of the offering; AppViewX documentation labels it Beta.
  Vendor's wording: FALCON (FN-DSA draft); key sizes 7176 and 14344 with SHAKE256
  Notes: Intro page marks FALCON (Beta). FIPS 206 not final per April 2025 press release ('upcoming'). Root-CA page lists FALCON as a PQC key type without the Beta label. Earliest version covered by the docs checked is 2026.1.0 (also 2026.2.0); earlier releases not confirmed.
  [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/intro_latest.html) · [Announcement](https://www.appviewx.com/news/appviewx-post-quantum-readiness-tools-help-enterprises-future-proof-devops-and-secops-against-new-cryptographic-threats/) · [KB or guide](https://docs.appviewx.com/2026.2.0/oxy_ex/create_root_ca.html)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### AVX ONE CLM

- **Crypto inventory**. Models: CLM inventory (Server, Client, Code Signing, Root, Intermediate). From AVX ONE 2026.2.0. How to get it: software update.
  What to do: Use CLM discovery to find composite and PQC certificates; verify per-CA PQC issuance with AppViewX before enrolling from third-party CAs.
  Vendor's wording: Composite certificates (example MLDSA44-RSA2048-PSS-SHA256) shown in inventory
  Notes: Composite certificates can enter CLM by Enroll Certificate (CLM), Issue Certificate (PKI), upload or discovery. Compliance checks are skipped for composite certificates. Page names no third-party CAs and does not say which can issue ML-DSA/composite. 2026.2.0 is the docs release checked; earlier releases not confirmed.
  [Source, vendor docs](https://docs.appviewx.com/2026.2.0/cert_guide_0.html) · [Announcement](https://www.appviewx.com/news/appviewx-arms-enterprise-clm-teams-for-post-quantum-migration-and-ai-adoption-in-latest-product-release/)

### AVX ONE Quantum Trust Hub (QTH)

- **Crypto inventory**. Models: Quantum Trust Hub (CLM add-on module; standalone since Oct 2026). From AVX ONE 2025.0. How to get it: software update.
  What to do: Run the free PQC readiness scan or licensed QTH to inventory RSA/ECC use; re-run after any algorithm advisory to find lattice-based assets.
  Vendor's wording: Discovery and classification of RSA, ECC and other algorithms as quantum-vulnerable, quantum-resistant or hybrid; CBOM output; maps to ML-DSA and SLH-DSA alternatives
  Notes: Scans: code, configuration, certificate. Agentless via Tenable and Qualys scan data (Qualys added Oct 2026), CBOM/SBOM import, ServiceNow CMDB enrichment; agent-based Config/Code Scan agents. Launch blog lists On-Prem, SaaS and Managed Kubernetes (EKS, AKS, GKE) deployment; 2026 docs do not state deployment. Unlicensed users get read-only PQC readiness view of existing certificate inventory; full module needs added license. Oct 29, 2026 release says 'now available as a standalone solution'. First posted October 27, 2025 in the 2025.0 docs; 2026.1.0 and 2026.2.0 docs also cover it.
  [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/quantum_trust_hub.html) · [Announcement](https://www.appviewx.com/news/appviewx-expands-quantum-trust-hub-with-cryptographic-discovery-posture-management-and-remediation/) · [KB or guide](https://docs.appviewx.com/2026.2.0/oxy_ex/licensing_and_acf.html)

### AVX ONE PQC Assessment Tool

- **Crypto inventory**. Models: PQC Assessment Tool (CBOM generator). From n/a (launched April 2025). How to get it: not stated.
  What to do: Use the tool to produce a CBOM of code and certificates before planning migration.
  Vendor's wording: Scans code, dependencies, configs and certificates; CBOM in CycloneDX or CSV; PQC readiness score
  Notes: Sign-up required; page does not say free or paid. CI/CD support: GitHub Actions and AWS CodeBuild; GitLab and Jenkins listed as coming soon (May 16, 2025 post; may have changed).
  [Source, vendor announcement](https://www.appviewx.com/blogs/appviewx-avx-one-pqc-assessment-tool-kickstart-your-pqc-readiness-journey-with-complete-cryptographic-visibility/) · [Announcement](https://www.appviewx.com/news/appviewx-post-quantum-readiness-tools-help-enterprises-future-proof-devops-and-secops-against-new-cryptographic-threats/)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **AVX ONE PKI (PKIaaS) (HSM-protected CA keys for PQC/Composite CAs)**: The vendor says the HSM option is not supported for PQC and Composite crypto models, so HSM-protected CA keys get no PQC. Root-CA page: 'For PQC and Composite crypto models, the HSM option is not supported.' Product page lists HSM integrations (Fortanix, Utimaco, Entrust, Thales, AWS CloudHSM, Azure Key Vault) and says 'HSM-backed PQC key generation supports quantum-safe CA creation and issuance.' Docs and marketing conflict; docs treated as authoritative. Product page gives no FIPS 140 level. Checked against the AVX ONE 2026.2.0 docs; no version has the feature. Claim check: Product page (https://appviewx.com/products/pki/) says HSM-backed PQC key generation is supported; 2026.2.0 docs say HSM is not supported for PQC/Composite CAs. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/create_root_ca.html)
- **AVX ONE PKI (PKIaaS) (Standard CA backend (Cloud CA, GCP-backed))**: The vendor says PQC signing is enabled only for the PKIaaS Native CA, so the Standard CA backend gets no PQC. Intro page: PQC signing 'Enabled only for PKIaaS Native CA'. 2026.2.0 on-prem release notes list a guided 'Migration from AppViewX Standard CA to AppViewX Native CA (PQC-Ready)' and CA migration from GCP CAS, ADCS and EJBCA with optional PQC/hybrid support. Checked against the AVX ONE 2026.2.0 docs; no version has the feature. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/intro_latest.html) · [KB or guide](https://docs.appviewx.com/2026.2.0/oxy_ex/feature_request_on-prem.html)
- **AVX ONE PKI (PKIaaS) (On-premises AVX ONE deployment)**: Intro page describes PKIaaS as multi-tenant SaaS. Product page says platform 'deployed on-prem or SaaS'. 2026.2.0 on-prem release notes describe PKI as cloud-based PKI-as-a-Service and list PKI migration features, but no page confirming PQC CA creation on an on-prem install was found. Not determined. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/intro_latest.html) · [KB or guide](https://docs.appviewx.com/2026.2.0/release_notes_onprem.html)
- **AVX ONE PKI (PKIaaS) (ML-KEM (FIPS 203) / key establishment)**: PKI Consortium matrix (archived, no longer maintained) lists AVX ONE PKIaaS ML-KEM as not available and 'ML-KEM and composite signatures under evaluation'; composite has since shipped. No vendor page found showing ML-KEM. PKI issues certificates only; session keys belong to the systems using the certificates. Key exchange: not post-quantum ready. Claim check: AppViewX's April 2025 press release names FIPS 203 among the algorithms for "PQC-ready certificates". FIPS 203 is the ML-KEM key-encapsulation standard. The PKI Consortium matrix linked here lists AVX ONE PKIaaS ML-KEM as not available. [Source, third party](https://pkic.org/wg/pqc/pqccm/)
- **AVX ONE CLM (Third-party CA integrations (public and private CAs))**: CLM page says it integrates with multiple CAs; no list of PQC-capable supported CAs found on the pages opened. 2026.2.0 on-prem release notes mention CA migration from GCP CAS, ADCS and EJBCA with optional PQC/hybrid support. AD CS native ML-DSA needs Windows Server 2025 May 2026 update and new CAs only (per vendor blog citing Microsoft). [Source, vendor docs](https://docs.appviewx.com/2026.2.0/cert_guide_0.html)
- **AVX ONE Code Signing (AVX Code Signing (hosted or on-premises))**: Guide says AVX PKI issues PQ-only certs (ML-DSA, SLH-DSA) for internal use and Windows support is through CNG providers only; it does not say AVX Code Signing signs with ML-DSA or SLH-DSA today. Docs landing page for Code Signing does not mention PQC. Policy engine blocks new RSA-2048 keys. [Source, vendor docs](https://www.appviewx.com/blogs/post-quantum-code-signing-guide/) · [KB or guide](https://docs.appviewx.com/2026.2.0/sign_guides.html)
- **AVX ONE KUBE+ (Cloud Native) (Kubernetes certificate lifecycle management)**: 2026.2.0 KUBE release items (policy assignment, CA connector creation) have no PQC content. Not a statement that PQC is absent. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/feature_request_on-prem.html)
- **AVX ONE SSH Key Lifecycle Management (SSH key and certificate management)**: No PQC SSH algorithm support found. QTH press release says QTH works with SSH Key Lifecycle Management to remediate weak SSH keys found in PQC assessment (assessment, not PQC keys). [Source, vendor docs](https://docs.appviewx.com/2026.2.0/oxy_ex/feature_request_on-prem.html) · [Announcement](https://www.appviewx.com/news/appviewx-expands-quantum-trust-hub-with-cryptographic-discovery-posture-management-and-remediation/)
- **AVX ONE platform (AVX ONE management console and API (SaaS and on-prem))**: No page states hybrid ML-KEM TLS on the AVX ONE web UI or API. Not determined. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/release_notes_onprem.html)
- **AVX ONE Agent Identity Security / zero trust (Agent Identity Security)**: Docs landing page lists the module (discovers, secures, governs AI agents); no PQC content seen. Its guide pages were not opened. [Source, vendor docs](https://docs.appviewx.com/2026.2.0/)
- **AVX ONE (all products) (Versions 2023.1 and earlier (2022.1, 2021.1, 2020.x, 2019.x, 12.x, 11.x))**: Older release: the gear can update in place to a release with PQC. Past end of technical support; vendor says fix packs on older releases cease once a newer release exists. Vendor does not state these versions cannot get PQC; the finding is end of support. Policy applies to on-prem, hosted and SaaS alike; SaaS moves to latest without customer action. [Source, vendor announcement](https://appviewx.com/appviewx-software-version-end-of-life-eol-notice/)
- **AVX ONE (all products) (Version 2024.0 (released November 18, 2024))**: Older release: the product can update in place to a release with PQC. Supported until December 31, 2026 (28 days from checked\_date). Docs hub shows 2024.0 guides but no PQC content was confirmed for it. Vendor does not state it cannot get PQC. [Source, vendor announcement](https://appviewx.com/appviewx-software-version-end-of-life-eol-notice/)
- **AVX ONE (all products) (Version 2025.0 (released November 14, 2025) and 2026.1.0 (February 19, 2026))**: Composite certificates are documented in 2026.2.0 docs and tied to the Summer 2026 release; whether 2025.0 or 2026.1.0 on-prem installs have them was not confirmed. 2026.3.0 (October 8, 2026) is on the EoL table; its PQC content was not found. [Source, vendor announcement](https://appviewx.com/appviewx-software-version-end-of-life-eol-notice/) · [KB or guide](https://docs.appviewx.com/2026.2.0/release_notes_onprem.html)
