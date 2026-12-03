# Claroty

**No public position found.** No PQC feature, plan or detection tooling found in public sources.

Category: OT and IoT security. Scope: Claroty products, including Medigate.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/claroty.csv](../data/vendors/claroty.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Can't be upgraded

- **Continuous Threat Detection (CTD) (CTD software 5.1.x and earlier (5.0.12, 4.9.x, 4.8.x, 4.7.x and older); 5.2.2 in extended support to June 2026)**: End of life; will not get Other. Upgrade CTD to 5.2.3 or later per the vendor's upgrade-path column; the vendor states no PQC feature for any release. [Source, vendor docs](https://claroty.com/support-policy)
- **xDome Secure Access (SRA) (xDome Secure Access 4.0.2 and earlier (3.x, 4.0.x))**: End of life; will not get Other. Move to xDome Secure Access 5.1.x or 5.2.x to stay supported; the vendor states no PQC feature for any release. [Source, vendor docs](https://claroty.com/support-policy)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **xDome (xDome (SaaS platform))**: Public datasheet landing page describes xDome as a modular SaaS platform; no TLS, cipher, FIPS or quantum wording. The downloadable PDF behind the #download-file form was not read. [Source, vendor docs](https://claroty.com/resources/datasheets/claroty-xdome)
- **xDome (xDome (SaaS platform))**: No crypto inventory, CBOM or weak-cipher/certificate discovery feature found on the page or in site-limited searches of claroty.com. Not a claim that none exists. [Source, vendor docs](https://claroty.com/resources/datasheets/claroty-xdome)
- **xDome (xDome Collection: Edge)**: Edge page: collector runs on existing infrastructure, offered as cloud, on-prem or portable container, with xDome and CTD. Page does not mention encryption, TLS, FIPS or quantum. [Source, vendor docs](https://claroty.com/platform/edge)
- **xDome Secure Access (SRA) (xDome Secure Access)**: Page says available in cloud and on-premise models; Zero Trust framework. No mention of encryption, TLS, FIPS or quantum. [Source, vendor docs](https://claroty.com/industrial-cybersecurity/xdome-secure-access)
- **xDome Secure Access (SRA) (xDome Secure Access)**: No cipher, TLS version or FIPS statement on the public page; SOC 2, ISO 27001 and GDPR are referenced only as certifications. [Source, vendor docs](https://claroty.com/industrial-cybersecurity/xdome-secure-access)
- **Continuous Threat Detection (CTD) (CTD (on-premises platform))**: CTD page calls it an on-prem CPS protection platform; no models, part numbers, encryption, TLS, FIPS or quantum wording. Datasheet at /resources/datasheets/continuous-threat-detection was opened but its PDF is behind a download form. [Source, vendor docs](https://claroty.com/industrial-cybersecurity/ctd)
- **Continuous Threat Detection (CTD) (CTD sensors and appliances)**: No sensor/appliance model names or part numbers visible on the public landing page; PDF is behind a download form (not accessed). [Source, sales contact only](https://claroty.com/resources/datasheets/continuous-threat-detection)
- **Continuous Threat Detection (CTD) (CTD (on-premises platform))**: No crypto inventory or CBOM capability stated on the page. Not a claim that none exists. [Source, vendor docs](https://claroty.com/industrial-cybersecurity/ctd)
- **Medigate by Claroty (xDome for Healthcare) (xDome for Healthcare)**: Page mentions Medigate only in customer quotes (now Claroty); no encryption, TLS, FIPS or cryptography wording. The word Quantum there is the Check Point product name. [Source, vendor docs](https://claroty.com/healthcare-cybersecurity/xdome-for-healthcare)
- **Medigate by Claroty (xDome for Healthcare) (Healthcare Secure Access)**: Healthcare Secure Access is listed in site navigation; no crypto detail on the pages read. Same product family as xDome Secure Access. [Source, vendor docs](https://claroty.com/healthcare-cybersecurity/xdome-for-healthcare)
- **Claroty Cloud / trust (Claroty Trust Center)**: Trust Center lists SOC 2 Type 2, ISO 27001/27701/27017/27018, C5, CSA STAR L2, SOC 3, TISAX; audit reports require an NDA. No FIPS, encryption, TLS or quantum mention. [Source, nda](https://claroty.com/trust)
- **Claroty (company-level) (Nexus article: Quantum Compliance Leap)**: Claroty-published Nexus article (April 7, 2025, by Cristin Flynn Goodwin) discusses NIST PQC standards generally; does not mention any Claroty product, ML-KEM/ML-DSA by acronym, crypto inventory or CBOM. Thought leadership, not a product statement. [Source, vendor announcement](https://nexusconnect.io/articles/the-quantum-compliance-leap-preparing-for-q-day)
- **Claroty (company-level) (Social post on PQC podcast)**: Claroty post dated 2026-08-15 promoting a Nexus Podcast episode with a Keyfactor speaker on PQC readiness for CPS. Says nothing about Claroty product support. [Source, vendor announcement](https://infosec.exchange/@Claroty/117100901907107013)
- **Claroty (all products) (NIST CMVP validated modules)**: Searched the NIST CMVP validated-modules search by vendor name on December 3, 2026: no certificates for Claroty (active status) and none for Medigate (all statuses). Historical Claroty entries were not searched. Products may embed a validated module from another vendor; not stated publicly. [Source, vendor docs](https://csrc.nist.gov/projects/cryptographic-module-validation-program)
- **Continuous Threat Detection (CTD) (CTD hardware appliances and sensors: end-of-sale or end-of-support)**: Support policy is software-only (scope note: CTD and xDome Secure Access). No Claroty-published appliance or Medigate collector model list, end-of-sale or EOL notice found on public pages; docs.claroty.com did not resolve (DNS failure). Datasheet PDFs are form-gated and not read. Only a reseller listing shows a CTD small appliance, not used here. [Source, sales contact only](https://claroty.com/support-policy)
