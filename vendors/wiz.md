# Wiz

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Cloud, Security tools.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/wiz.csv](../data/vendors/wiz.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Wiz Cloud (CNAPP)

- **SSH**. Models: Host configuration auditing and external scanning; SaaS. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: not stated.
  What to do: Check SSH servers and web servers show up in the PQC findings and upgrade those flagged as lacking hybrid key exchange.
  Vendor's wording: SSH key exchange (weak KEX flagged); checks SSH configs, system crypto policies, web server settings for hybrid PQC
  Notes: Jan 2026 post lists dynamic external scanning (weak SSH KEX), secret scanning for SSH private keys and TLS certificates, and host configuration auditing for quantum-safe hybrid use. Same post lists PQC-aware code scanning and software lifecycle tracking by component version as coming soon; May 2026 post does not confirm the latter. Addendum 2: Reads config files and flags weak SSH KEX; config state is not a live handshake test. SSH key exchange check, but Wiz does not implement SSH.
  [Source, vendor announcement](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)
- **TLS · X25519MLKEM768**. Models: Wiz PQC Tester; SaaS. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: not stated.
  What to do: Run your public domains through the tester and enable hybrid ML-KEM on any that fail.
  Vendor's wording: Tests for hybrid key exchange such as X25519MLKEM768
  Notes: Free public web tool that scans a domain for post-quantum key exchange support. Page gives the example group X25519MLKEM768 only; it does not list other groups or say whether it detects non-NIST hybrids. Checks other people's servers, not Wiz platform TLS. No announcement date on page. Addendum 2: Probe of the target server for hybrid key exchange such as X25519MLKEM768 (page text); tests server-side support only, and does not say which groups beyond that example it probes. The tool tests key exchange, it does not implement it, so pqc\_key\_exchange is n/a, not yes.
  [Source, vendor docs](https://www.wiz.io/pqc-tester) · [Announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Wiz Cloud (CNAPP)

- **Crypto inventory**. Models: Wiz for PQC Readiness: cryptographic inventory; SaaS. How to get it: not stated.
  What to do: Open the Cryptographic Readiness board in your Wiz tenant and review PQC findings for your cloud assets.
  **Claim check:** The May 2026 post says Wiz "validates the use of PQC-compliant Key Encapsulation Mechanisms (KEMs) like ML-KEM to neutralize" HNDL risk; this is detection of configuration, and finding or flagging a gap does not neutralize anything or prove a live ML-KEM key exchange.
  Vendor's wording: Detects RSA, ECC, 3DES, RC4, SHA-1, TLS 1.1, SSH keys and certs with key lengths; checks for ML-KEM key exchange
  Notes: Blog says GA for all Wiz customers and included in Wiz Cloud. Inventory covers cloud-managed services (AWS KMS, load balancers, API gateways), TLS and SSH on public endpoints, certificates and SSH keys, and libraries in third-party apps and container images. Adds PQC support fields at technology and hosted-technology level. Page does not say whether it is on by default or give version or tenant prerequisites. The linked technical doc (docs.wiz.io/docs/pqc-solutions) could not be opened (HTTP 429 bot checkpoint), so detection rule details are unverified. Addendum 2: Detection and inventory product: Wiz does not itself establish session keys with ML-KEM. No page opened says it tests the negotiated TLS key exchange group on live endpoints; described methods are cloud-service config reads, external scanning (Jan 2026 post says detection "focuses on" weak SSH KEX) and host config checks. No performance figures published.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)
- **Crypto inventory**. Models: PQC Readiness Framework and PQC Lens; SaaS. How to get it: not stated.
  What to do: Use the HNDL phase to find endpoints without ML-KEM hybrid key exchange, and ask Wiz how it will treat findings if ML-KEM is deprecated.
  **Claim check:** Phase wording "Identity and Signature Resiliency" and "Q-Day preparedness" implies signature readiness, but the post only inventories RSA/ECC artifacts and states no PQC signature check.
  Vendor's wording: ML-KEM (KEM validation), RSA/ECC inventory; no ML-DSA or SLH-DSA validation stated
  Notes: Three phases: Legacy Resiliency (classical breaks), HNDL Risk (validates PQC KEMs such as ML-KEM), Identity and Signature Resiliency (inventory only of RSA/ECC). Jan 2026 post defines PQC support as NIST standards in use or negotiable, hybrid accepted; OpenSSH counts only at 10.0+ (mlkem768x25519-sha256), earlier sntrup761x25519 not counted. Wiz treats ML-KEM as the target. No Wiz statement found reacting to the Dec 2, 2026 lattice-attack disclosure. Addendum 2: Detection and prioritization only; it does not implement PQC. The third phase inventories RSA/ECC and does not validate ML-DSA or SLH-DSA use.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)
- **Crypto inventory**. Models: Cloud services cryptographic bill of materials (CBOM); SaaS. How to get it: not stated.
  What to do: Ask Wiz whether CBOM export in a standard format exists before promising one to auditors.
  Vendor's wording: Algorithm, key length and ownership per cloud resource
  Notes: Jan 2026 post says Wiz surfaces cryptographic metadata in inventory as a Cloud services CBOM and calls the capability an ACDI tool with CBOM as one output. May 2026 post only says the inventory can help quickly create a CBOM. Neither page names an export format (e.g. CycloneDX) or a download feature. Addendum 2: Inventory output only, no key exchange tested.
  [Source, vendor announcement](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)

### Wiz Code

- **Crypto inventory**. Models: Wiz Code (SAST/IaC) PQC inventory input; SaaS. How to get it: not stated.
  What to do: Enable Wiz Code scanning on repos and IaC and confirm with Wiz which crypto rules apply to your languages.
  **Claim check:** The post says Wiz "helps you build cryptographic agility" by scanning IaC and host configs; the tooling only flags hard-coded crypto, it does not make a customer system able to swap algorithms.
  Vendor's wording: Hard-coded crypto dependencies and insecure configs in IaC and source; specific algorithms not listed
  Notes: May 2026 post says crypto inventory assessments are enhanced through Wiz Code and that IaC templates and host configs are scanned for hard-coded crypto. Jan 2026 post listed PQC-aware code scanning as coming soon. No rule list, languages or SDK coverage given, so GA depth is unclear. Addendum 2: Static scanning of source and IaC; no key exchange tested and no performance data.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)

### Wiz CLI and IDE extension

- **Crypto inventory**. Models: Wiz CLI (wizcli) CI/CD guardrails; Wiz IDE Extension; SaaS. How to get it: not stated.
  What to do: Add Wiz CLI to pipelines and ask Wiz for the minimum wizcli version and policy that covers crypto findings.
  Vendor's wording: Not listed
  Notes: Post says CLI with SAST and IaC scanning can block non-compliant configurations in CI/CD and the IDE extension flags PQC-vulnerable configs while coding. No wizcli version, flag or policy name given. The CLI is a scanner; nothing found on its own transport crypto or binary signing. Addendum 2: Scanner in CI/CD; no key exchange tested.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)

### Wiz Sensor and agents/connectors

- **Crypto inventory**. Models: Wiz Runtime Sensor; SaaS. How to get it: not stated.
  What to do: Deploy the Runtime Sensor on workloads where agentless scans lack traffic detail and ask Wiz for the minimum sensor version.
  Vendor's wording: PQC-vulnerable traffic detection; method not described
  Notes: Post says Runtime Sensors augment agentless scans with real-time telemetry to detect PQC-vulnerable traffic and that inventory is enhanced through the sensor. No sensor version, supported OS or what it inspects stated. Separate from sensor-to-Wiz transport crypto (see next row). Addendum 2: Post says it detects PQC-vulnerable traffic; the page does not say it checks the TLS key exchange group, and no overhead figures are published.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)

### Wiz for Gov (FedRAMP High)

- **Crypto inventory**. Models: Wiz for Gov; SaaS. How to get it: not stated.
  What to do: If you use Wiz for Gov, confirm with Wiz that PQC Readiness is enabled in your Gov tenant.
  Vendor's wording: Same as Wiz Cloud PQC Readiness; no differences stated
  Notes: Post says PQC Readiness is included in the FedRAMP High authorized Wiz for Gov environment. Trust Center says to contact Wiz or the Wiz for Gov support address for Gov details. Nothing on FIPS validation of Wiz modules or PQC in Gov transport. Addendum 2: Same detection scope as commercial; no key exchange of its own tested.
  [Source, vendor announcement](https://www.wiz.io/blog/wiz-for-pqc-readiness) · [KB or guide](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Wiz platform (portal, API, sensors, connectors, CLI transport) (Wiz SaaS endpoints and client-to-Wiz TLS; SaaS)**: Wiz Trust Center page (SafeBase) lists compliance and defers technical info to Wiz Docs; it does not mention TLS groups or PQC for Wiz's own endpoints. docs.wiz.io could not be opened. No public statement found on hybrid ML-KEM for the Wiz portal, API, sensor, connector or CLI channels. [Source, vendor docs](https://trust.wiz.io/)
- **Wiz CLI and IDE extension (wizcli binary and artifact signing; SaaS)**: Wiz CLI landing page fetched; it has no PQC or signature-algorithm statement. Release/download docs are on docs.wiz.io, which could not be opened. Addendum 2: Signing row, so pqc\_key\_exchange is n/a. [Source, vendor docs](https://www.wiz.io/lp/wiz-cli)
- **Wiz Defend (Wiz Defend (threat detection and response); SaaS)**: Wiz Defend product page fetched; no PQC or crypto statement. PQC posts name Code, Runtime Sensor, DSPM and CLI as inputs, not Defend. [Source, vendor docs](https://www.wiz.io/platform/wiz-defend)
- **Wiz Cloud (CNAPP) (PQC support rule: software Wiz does not count as PQC-supported (OpenSSH below 10.0, sntrup761x25519, pre-August 2024 PQC); SaaS)**: Wiz states its own definition of PQC support: NIST standards in use or negotiable, hybrid accepted. It says OpenSSH is not compliant below release 10.0 (April 2025) even though 9.0 defaulted to hybrid sntrup761x25519, because NIST did not choose that algorithm, and pre-August 2024 PQC is experimental and not compliant. This is how Wiz classifies customer software, not a statement that a Wiz product lacks a feature. Wiz does not name ML-KEM replacements beyond ML-KEM itself. Addendum 2: Classification rule, not an implementation. [Source, vendor announcement](https://www.wiz.io/blog/preparing-for-post-quantum-cryptography)
