# CyberArk

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Identity, Certificates. Scope: CyberArk, including Venafi. CyberArk is now part of Palo Alto Networks.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/cyberark.csv](../data/vendors/cyberark.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform)

- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87, SLH-DSA**. Models: Trust Protection Platform / Foundation 25.1 and later; software. From 25.1. On by default. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to Trust Protection Platform 25.1 or later (current docs are 26.2), then pick an ML-DSA or SLH-DSA parameter set in policy; regenerate any keys made on pre-25.1 experimental PQ builds.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87; SLH-DSA (SHA2 and SHAKE, 128/192/256-bit, s and f variants, 12 parameter sets)
  Notes: Final FIPS 204 and FIPS 205 algorithms are listed on the algorithm-types page for 25.1 and 26.2, as signature algorithms for certificate and key generation. 25.1 upgrade notes say the old registry setting PostQuantum Experimental is no longer needed and PQ algorithms are available by default. This is certificate and key issuance, not session key exchange; the pages list no ML-KEM. Release dates for 25.1 and 26.2 are not printed on the pages opened.
  [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/25.1/TopNav/Content/pkix-algorithms.php) · [KB or guide](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/important_considerations.php)
- **TLS · ML-DSA-44, ML-DSA-65, composite-ML-DSA**. Models: Trust Protection Platform / Foundation 25.1 and later; software. From 25.1 (draft-19 format from 26.2). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Before upgrading from 25.1 through 26.1 to 26.2, export or record composite certificates you still need, then reissue them under the 26.2 composite format after the upgrade.
  Vendor's wording: Composite ML-DSA signatures: ML-DSA-44/RSA-2048-PSS, ML-DSA-65/ECP384, ML-DSA-65/Brainpool P-256, ML-DSA-65/Ed25519 and others listed on the page
  Notes: Composite (hybrid) signature algorithms pair ML-DSA with RSA, ECDSA or EdDSA. Versions 25.1 through 26.1 used an earlier IETF draft; 26.2 implements draft-ietf-lamps-pq-composite-sigs-19, still a draft, and the 26.2 upgrade permanently deletes private keys, certificates and CSRs of pre-26.2 composite certificates (no conversion). Hybrid here is a signature hybrid, not a key-exchange hybrid.
  [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/pkix-algorithms.php) · [KB or guide](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/important_considerations.php)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Microsoft CA driver, Trust Protection Foundation 26.2; software. From 26.2. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to 26.2 and issue ML-DSA certificates through a standalone Windows Server 2025 Microsoft CA; ask the vendor before using other CA versions.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204)
  Notes: Release note says issuing ML-DSA certificates through the Microsoft CA driver is validated against a standalone Windows Server 2025 certificate authority. No statement on other CA versions or enterprise CAs.
  [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php) · [KB or guide](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/important_considerations.php)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: CAPI driver, Trust Protection Foundation 26.2; software. From 26.2. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Upgrade to 26.2 and target Windows Server 2025 or later if you need ML-DSA keys in the Windows certificate store; do not plan on IIS or TLS use yet.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204)
  Notes: The CAPI driver generates ML-DSA keys centrally and remotely on Windows Server 2025 and later and places the certificates in the Windows certificate store. The release note says Windows does not yet support ML-DSA for TLS, so these certificates cannot be bound to IIS.
  [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php)

### CyberArk Code Sign Manager, Self-Hosted (formerly Venafi CodeSign Protect; part of Trust Protection Foundation)

- **Other · ML-DSA, SLH-DSA**. Models: Code Sign Manager (CodeSign Protect) 25.1 and later; software. From 25.1. On by default. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Upgrade to 25.1 or later, choose a PQ algorithm in the CodeSign template, and renew or recreate any experimental PQ signing objects.
  Vendor's wording: Post-quantum signing algorithms in environment templates and projects (names not listed on the cited page; the platform list adds ML-DSA and SLH-DSA)
  Notes: 25.1 release note: several dozen new algorithms are available in CodeSign Protect environment templates and projects, including post-quantum algorithms. 25.1 upgrade notes say PQ keys in single-user keypair environments are regenerated automatically, single-user certificate environments need manual renewal, and per-user environments must be deleted and recreated. No LMS or XMSS found on the pages opened.
  [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/25.1/TopNav/Content/Release-Documents/What_s_New_in_Venafi_Platform.php) · [KB or guide](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/important_considerations.php)

### Palo Alto Networks Next-Gen Trust Security (special release of CyberArk Certificate Manager - SaaS)

- **TLS · ML-DSA**. Models: Next-Gen CAs (default ML-DSA CAs); software. From n/a. On by default. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: In Next-Gen Trust Security choose an ML-DSA CA and an ML-DSA key algorithm in the request policy; leave classical keys only where PQ is not needed.
  **Claim check:** The March 2026 press release says the product accelerates the transition to a post-quantum future, but it names no algorithms; only the docs page shows ML-DSA signatures, with no ML-KEM or hybrid.
  Vendor's wording: ML-DSA (FIPS 204); classical RSA, ECDSA and EdDSA certificates can also be issued
  Notes: Docs say Next-Gen CAs use ML-DSA, there are default ML-DSA CAs, and a chain with a post-quantum CA cannot include a CA with a classical key. A post-quantum CA can still issue classical-key certificates, which are not quantum-resistant. The page does not label the feature preview or GA; the product was announced available on March 23, 2026. No hybrid or composite certificates described; parameter set not stated.
  [Source, vendor docs](https://docs.paloaltonetworks.com/next-gen-trust-security/next-gen-trust-security/about-vaas/co-overview-issuing-certs/next-gen-ca-overview/about-post-quantum-certificates) · [Announcement](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-introduces-next-generation-trust-security-to-automate-and-future-proof-digital-resilience)

## Planned or in preview

### CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform)

- **TLS · ML-DSA, SLH-DSA**. Models: Trust Protection Platform before 25.1 (experimental PQ); software. From before 25.1. Preview (October 2, 2024). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Do not keep experimental PQ keys from versions before 25.1; upgrade to 25.1 or later and regenerate them.
  **Claim check:** The 2024 press release says teams can confidently issue certificates and sign code with ML-DSA and SLH-DSA, but the product docs call that support experimental and invalidated the keys twice (24.3, 25.1).
  Vendor's wording: Experimental ML-DSA and SLH-DSA (pre-final standards)
  Notes: Oct 2, 2024 Venafi press release says the latest TLS Protect and CodeSign Protect versions support NIST-approved post-quantum algorithms such as ML-DSA and SLH-DSA. The 26.2 upgrade notes say these early keys were experimental, needed a Windows registry setting (PostQuantum Experimental) and were invalidated at 24.3 and again at 25.1, when support moved to the final FIPS 204 and 205. The live cyberark.com press URL now redirects to a Palo Alto Networks page, so the link here is the archived copy.
  [Source, vendor announcement](https://web.archive.org/web/20260216224636/https://www.cyberark.com/press/venafi-unveils-new-product-capabilities-to-help-organizations-prepare-for-a-multi-cloud-and-post-quantum-future/) · [KB or guide](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/important_considerations.php)

### CyberArk Zero Touch PKI (formerly Venafi Zero Touch PKI)

- **Other · ML-DSA**. Models: Zero Touch PKI (SaaS); software. From n/a. Preview. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Use Zero Touch PKI ML-DSA certificates for testing only; keep production PKI on classical keys until the vendor drops the evaluation-only wording.
  Vendor's wording: ML-DSA (FIPS 204)
  Notes: Docs list ML-DSA for quantum-safe signatures. They say PQ certificates are available for evaluation and testing only, not critical production, and Palo Alto Networks accepts no responsibility for outages from PQC in production. Parameter set not stated; no hybrid or ML-KEM.
  [Source, vendor docs](https://docs.venafi.cloud/ztpki/getting-started/supported-algorithms-and-standards/)
- **Other · SLH-DSA**. Models: Zero Touch PKI (SaaS); software. From n/a. Preview (July 22, 2026). Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Consider SLH-DSA only for long-lived test roots; production use is not endorsed by the vendor yet.
  Vendor's wording: SLH-DSA (FIPS 205)
  Notes: Enhancements entry dated July 22, 2026 says Zero Touch PKI can now issue post-quantum ready certificates using SLH-DSA (FIPS 205), a hash-based option for high-value roots of trust where signature size and speed matter less. Algorithms page still says PQ certificates are for evaluation and testing only.
  [Source, vendor docs](https://docs.venafi.cloud/ztpki/getting-started/supported-algorithms-and-standards/) · [Announcement](https://docs.venafi.cloud/enhancements/) · [KB or guide](https://docs.venafi.cloud/enhancements/)

## Can't be upgraded

- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Servers on Windows Server 2012; software)**: Not supported, per the vendor's supported-models list for the PQC release. Newer hardware is needed. Rebuild the Trust Protection Platform server on a supported newer Windows Server before upgrading to 25.1 or later. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/deprecated_features.php)
- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Trust Protection Platform 22.4 and earlier; software)**: Not supported, per the vendor's end-of-support notice. Move off 22.4 and earlier by upgrading in supported steps to 25.1 or later; check the vendor life-cycle page for your version's support end date. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/25.1/TopNav/Content/Install/r-supported-upgrade-paths-tpp.php)
- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (CAPI-generated ML-DSA certificates used for IIS or TLS bindings (26.2); software)**: Not supported, per the vendor's own documentation. Keep IIS and other Windows TLS endpoints on RSA or ECC certificates until Microsoft adds ML-DSA for TLS; ask the vendor for the next driver update. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php)
- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Panorama driver, Trust Protection Foundation 26.2; software)**: Not supported, per the vendor's own documentation. Do not plan to push PQ certificates to Panorama-managed firewalls with this driver yet; keep RSA or ECC (P-256, P-384) there. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Trust Protection Platform / Foundation (all versions); software)**: No cryptographic inventory or CBOM feature found in the 26.2 and 25.1 release notes or upgrade notes. The product discovers certificates, including post-quantum ones, through some drivers; that is certificate inventory, not an algorithm or CBOM report. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php)
- **CyberArk Certificate Manager - Self-Hosted (now Palo Alto Networks Trust Protection Foundation; formerly Venafi TLS Protect Datacenter / Trust Protection Platform) (Trust Protection Platform / Foundation (all versions); software)**: The platform's own web and API TLS is not described with ML-KEM or hybrid key exchange in the 25.1 or 26.2 release notes; the 26.2 algorithm list has signature and classical encryption entries only. [Source, vendor docs](https://docs.paloaltonetworks.com/trust-protection-foundation/Docs/26.2/TopNav/Content/Release-Documents/whats_new.php)
- **CyberArk Certificate Manager - SaaS (formerly Venafi TLS Protect Cloud) (Certificate Manager - SaaS (standard release); software)**: The Machine Identity Security docs What's New / Enhancements page and the site's search index mention post-quantum only for Zero Touch PKI; no ML-DSA or SLH-DSA for standard SaaS certificate issuance was found. The Palo Alto Networks Next-Gen Trust Security release (separate row) documents ML-DSA. [Source, vendor docs](https://docs.venafi.cloud/enhancements/)
- **CyberArk Certificate Manager - SaaS (formerly Venafi TLS Protect Cloud) (Certificate Manager - SaaS (standard release); software)**: Discovery and certificate inventory are documented; no cryptographic inventory or CBOM export for algorithms was found in the docs search index. [Source, vendor docs](https://docs.venafi.cloud/enhancements/)
- **CyberArk Workload Identity Manager (formerly Venafi Firefly) (Workload Identity Manager 1.x (Firefly); software)**: The overview and releases pages and the docs search index have no post-quantum, ML-DSA or ML-KEM entry for Workload Identity Manager. [Source, vendor docs](https://docs.venafi.cloud/firefly/deploy/releases/) · [KB or guide](https://docs.venafi.cloud/firefly/overview/)
- **CyberArk Privileged Access Manager and Identity (Privileged Access Manager (Self-Hosted, Privilege Cloud), CyberArk Identity; software)**: Searches of public CyberArk docs and blog turned up no post-quantum statement for these products. Search coverage of their docs was limited, not a full read.
- **CyberArk Secrets Manager (Conjur) (Secrets Manager, Self-Hosted and SaaS (Conjur), Credential Providers; software)**: Searches of public CyberArk docs and blog turned up no post-quantum statement for these products. Search coverage of their docs was limited, not a full read.
