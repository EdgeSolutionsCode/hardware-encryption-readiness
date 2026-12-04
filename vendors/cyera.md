# Cyera

**Detection tooling only.** Sells tooling that finds classical cryptography, but no PQC was found in the products themselves.

Category: Data security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/cyera.csv](../data/vendors/cyera.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Cyera Omni DSPM

- **Crypto inventory**. Models: SaaS platform (no model or part number published); n/a (SaaS). Announced (November 13, 2026). How to get it: none announced.
  What to do: Use Cyera to rank which data needs PQC migration first, but get algorithm-level crypto inventory from a separate tool.
  Notes: Vendor blog (Nov 13, 2026) says Cyera 'provides data and identity insights, risk prioritization and reporting to support PQC readiness assessments'. Existing encryption-status findings give an initial view of protection gaps; customers must add evidence from KMS, PKI and discovery tools. This is detection/prioritization of other systems, not PQC in the product itself. Page names NIST ML-KEM/ML-DSA/SLH-DSA only as standards context and does not describe a CBOM or algorithm-level inventory feature. No public Cyera doc or KB page tells customers how to view encryption-status findings: the help center (support.cyera.io) and docs.cyera.io both redirect to a sign-in page (customer-portal gate). The only public wording is a policy name, 'Data Encryption: Missing encryption of sensitive data increasing the risk of exposure' (https://www.cyera.com/blog/streamlining-data-security-policy-management-with-cyera, Apr 8, 2025).
  [Source, vendor announcement](https://www.cyera.com/blog/pqc-readiness-with-cyera-start-with-the-data-that-matters)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Cyera Omni DSPM (SaaS platform (no model or part number published); n/a (SaaS))**: The DSPM product page does not mention quantum, PQC, TLS versions/ciphers, or the algorithms protecting scanner-to-platform traffic. [Source, vendor docs](https://www.cyera.com/platform/dspm)
- **Cyera Omni DSPM (in-environment scanners) (Data scanners (name as described by vendor; no model published); n/a (SaaS))**: No public Cyera statement on scanner or in-environment scanning crypto details or PQC was found. Scanner transport and credential-storage algorithms are undocumented in public sources. [Source, vendor docs](https://www.cyera.com/platform/dspm)
- **Cyera Omni DSPM (SaaS platform (no model or part number published); n/a (SaaS))**: The platform page has no statement on encryption of Cyera-held metadata or classification results, and no PQC wording. [Source, vendor docs](https://www.cyera.com/platform)
- **Cyera Omni DLP (Omni DLP (endpoint/browser/gateway enforcement); n/a (SaaS))**: The Omni DLP page (endpoint, browser, gateway enforcement) does not mention quantum, PQC, or the crypto used by endpoint agents or gateways. [Source, vendor docs](https://www.cyera.com/platform/data-loss-prevention)
- **Cyera Identity Security (SaaS platform (no model or part number published); n/a (SaaS))**: The Cyera Identity page (non-human identity and AI agent discovery, governance, just-in-time access, secret rotation, secret scanning) has no mention of quantum, PQC or the crypto protecting its API connectors. Page says it deploys through agentless API connectors. Oasis Security platform is now sold as Cyera Identity (September 3, 2026). Blog (November 13, 2026) says API keys and tokens are distinct from encryption keys and does not claim PQC in the product. [Source, vendor docs](https://www.cyera.com/platform/identity)
- **Cyera Agent Guardian (SaaS platform (no model or part number published); n/a (SaaS))**: The Agent Guardian page lists (AI asset inventory, AI-SPM, AI runtime protection, browser security, activity monitoring). It names an AI Gateway Plugin, Platform APIs, Cyera Endpoint and Cyera Browser Shield as enforcement points. It has no PQC, quantum or cryptographic detail. Cy Agents (Cy Detect, Cy Triage etc.) are listed on the platform page with no crypto detail. [Source, vendor docs](https://www.cyera.com/platform/agent-guardian)
- **Cyera platform (vendor-level claim) (SaaS platform (no model or part number published); n/a (SaaS))**: Blog states Cyera's contribution to crypto-agility is keeping the work 'connected to the data, access and ownership decisions'; it makes no claim that Cyera's own products use ML-KEM, ML-DSA or any PQC algorithm. Cyera's site mentions quantum only in this blog and in generic terms. [Source, vendor announcement](https://www.cyera.com/blog/pqc-readiness-with-cyera-start-with-the-data-that-matters)
- **Cyera Omni DSPM (connector / Outpost) (Lightweight connector and Outpost deployment (no model or version published); n/a (SaaS))**: The on-prem page says: 'Cyera supports both connector-based and connector-less deployment in SaaS or Outpost environments.' Outpost keeps data inside the customer network. No supported-OS list, minimum version, end-of-support notice or encryption/TLS statement is public. Deployment Versions article (support.cyera.io/hc/en-us/articles/26291865419159-Deployment-Versions) requires a customer sign-in. No hardware or platform is stated as unable to get PQC. [Source, vendor docs](https://www.cyera.com/solutions/on-prem)
- **Cyera Identity (formerly Oasis Security) (Acquired product (Oasis Security platform); n/a (SaaS))**: Press release (Sept 3, 2026): acquisition of Oasis Security completed; the Oasis platform 'will operate as Cyera Identity'. No PQC wording. Acquired product inherits no stated PQC feature. [Source, vendor announcement](https://www.cyera.com/press-releases/cyera-completes-acquisition-of-oasis-security)
- **Ryft (acquired AI data lake) (Acquired product (Ryft); n/a (SaaS))**: Press release (April 23, 2026): Cyera acquires Ryft, described as a secure and automated data lake built for AI agents. The release does not say what the product becomes and has no PQC wording. [Source, vendor announcement](https://www.cyera.com/press-releases/cyera-acquires-ryft-to-extend-its-agentic-ai-security-platform)
