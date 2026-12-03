# What the US government recommends

This page lists what each US government body tells organizations to do about post-quantum cryptography (PQC), in plain steps, with a link to the official page. Sources checked December 3, 2026. Where a body says nothing on a point, we say nothing.

Read the "who it binds" line first. Most of these documents are requirements for federal agencies or national security systems. For everyone else they are the best public guidance on what to do, and they set the dates vendors build to. See [deadlines](deadlines.md) for the dates.

| Source | Date | Who it binds |
|---|---|---|
| [NSA advisory, "Immediate Actions to Push Toward Post-Quantum"](#nsa-advisory-and-press-release) | December 2, 2026 | Written for national security system (NSS) owners, operators and vendors. NSA says it may be shared broadly. |
| [NSA, CISA and ONCD joint statement](#joint-statement) | December 2, 2026 | No one. A statement of assessment and intent. |
| [Executive Order 14412](#executive-order-14412) | June 22, 2026 | Federal agencies. Contractors only through a future rule. |
| [NSA CNSA 2.0 FAQ](#nsa-cnsa-20-faq) | October 2026 (version 2.2) | National security systems and their vendors. |
| [NIST IR 8547 and FIPS 203, 204, 205](#nist-ir-8547-and-the-fips-standards) | October 2026; August 13, 2024 | NIST standards and guidelines, which federal agencies follow. |
| [CISA, NSA and NIST quantum-readiness fact sheet](#quantum-readiness-fact-sheet) | August 21, 2023 | No one. Encourages organizations, especially critical infrastructure. |
| [CISA product categories list](#cisa-product-categories) | January 23, 2026 | Written for federal civilian acquisitions. A guide for others. |
| [ACSC, CISA and NSA vendor questions](#vendor-questions) | July 2026, updated November 2026 | No one. A set of questions to use. |
| [G7 call to action](#g7-call-to-action) | September 3, 2026 | No one. |

## NSA advisory and press release

NSA's December 2, 2026 advisory, "Immediate Actions to Push Toward Post-Quantum," orders its steps so that "quick wins with the broadest reach" come first. It ties them to Executive Order 14412. It is written for NSS owners, operators and vendors, and it says the information "may be shared broadly to reach all appropriate stakeholders."

1. Inventory where cryptography is used: TLS, IPsec, SSH, PKI and certificates, code signing, Wi-Fi and identity credentials. Record the algorithms each system uses for key establishment, signatures and certificates. Flag systems with long-lived data that are mission critical, internet-facing or widely depended on. Produce "a simple list of products (make/model/patch level), owners, and where the algorithms are operationally used."
2. Move TLS services to TLS 1.3. Enable PQC settings where they exist, and otherwise configure the strongest approved classical options. If you need a hybrid key exchange, follow RFC 10024. Remove weaker elliptic curves and deprecated Diffie-Hellman groups.
3. Stand up PQC-capable certificate authorities and roots of trust, or ask your provider about theirs. The advisory says to verify RSA 3K or P-384 as the base size for roots when updating.
4. Replace or reissue certificates that use deprecated algorithms. Re-sign software, firmware and update packages with the new algorithms.
5. Update software and firmware to enable PQC, then configure the product to use only the approved profile: "Do not leave non-PQC defaults in place." For products with no update, ask the vendor about PQC readiness.
6. Triage what cannot be upgraded. Write a mitigation plan with the product, algorithm, criticality and path (plan of action, hardware refresh, or both). Isolate those systems and add live detection of weak cryptography.

The matching press release adds: put quantum-resistant firmware signatures and hardware roots of trust first because they "may be difficult or impossible to update after acquisition"; specify CNSA 2.0 in acquisitions; plan for hardware replacement when needed; and make sure systems have "sufficient processing power, memory, and capacity for future algorithm updates."

- Advisory: <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF>
- Press release: <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/>

## Joint statement

On December 2, 2026, the Office of the National Cyber Director, NSA and CISA said that recent advances in AI "do not present an immediate and widespread threat" to current cryptography. They also said it is "incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities." The statement sets no requirements and gives no steps. It says the administration has accelerated the effort begun under Executive Order 14412.

- <https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities>

## Executive Order 14412

Signed June 22, 2026. It binds federal agencies, and it directs them to:

1. Name a PQC migration lead within 30 days. That person owns the cryptographic inventory, a prioritized migration plan and cross-agency coordination.
2. Follow OMB guidance, due within 90 days, to review inventories of high value assets and high impact systems (excluding national security systems), move them to PQC key establishment by December 31, 2030 and PQC digital signatures by December 31, 2031, and submit a plan.

The order also tasks others. NIST runs a PQC migration pilot, to finish by December 31, 2027, and speeds up cryptographic module validations. The FAR Council is to propose a rule requiring covered contractors to comply with NIST FIPS, including PQC algorithms, by December 31, 2030. CISA and NIST are to publish guidance on the minimum elements of a cryptographic bill of materials within 270 days. For critical infrastructure it tasks sector risk management agencies to "assist" owners and operators in developing migration plans. It places no requirement on those owners and operators. The order states that it creates no rights enforceable against the United States.

- <https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/>

## NSA CNSA 2.0 FAQ

Version 2.2, October 2026. It binds national security systems and the vendors who sell to them. It says to:

1. Use the CNSA 2.0 algorithms: ML-KEM-1024 for key establishment, ML-DSA-87 for signatures, AES with 256-bit keys, and SHA-384 or SHA-512 (from the algorithm table in the December 2, 2026 advisory). LMS and XMSS are allowed for firmware and software signing.
2. Require CNSA 2.0 in all new NSS acquisitions from January 1, 2027, and phase out equipment that cannot support it by December 31, 2030.
3. Make sure firmware and update options are quantum resistant at the time of purchase, because "some components, like firmware update options, likely cannot be transitioned after purchase." A purchase of an updateable product may be accepted if the vendor commits by contract to a CNSA 2.0 update and there is a realistic deployment plan.
4. Buy for agility: even equipment bought before support is mandated should have enough memory and processing power to run new algorithms.

On hybrids, NSA says it will not require them and that "something marketed as hybrid or composite does not necessarily make it quantum resistant." It treats the IKEv2 hybrid as an exception, because standalone ML-KEM-1024 does not fit. See [where to start](where-to-start.md) for how we weigh that.

- <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>

## NIST IR 8547 and the FIPS standards

NIST Internal Report 8547, "Transition to Post-Quantum Cryptography Standards," was published in October 2026. It sets how NIST will retire quantum-vulnerable algorithms and so governs NIST standards and the federal guidance that follows them. It says to:

1. Treat "harvest now, decrypt later" as the reason to act now, "especially for data with long-term sensitivity." Systems that protect data with long-term confidentiality needs "warrant the earliest transitions."
2. Move key establishment first, in TLS and IKE. The report calls TLS an early priority and says TLS 1.3 gives "a practical near-term path to quantum-resistant key establishment, including through hybrid key-exchange mechanisms that combine ML-KEM with classical algorithms."
3. Identify systems that cannot support PQC and prioritize them "for replacement or decommissioning."
4. Use ML-KEM for key establishment. NIST says "at this time, ML-KEM is the only approved post-quantum key-establishment scheme based on public-key cryptography."

It states that agencies are required to support TLS 1.3 no later than January 2, 2030, citing OMB Memorandum M-26-15. The report's 2030 and 2035 dates are in [deadlines](deadlines.md).

The standards themselves, all published August 13, 2024: FIPS 203 (ML-KEM, key establishment), FIPS 204 (ML-DSA, signatures) and FIPS 205 (SLH-DSA, hash-based signatures).

- IR 8547: <https://csrc.nist.gov/pubs/ir/8547/final>
- FIPS 203: <https://csrc.nist.gov/pubs/fips/203/final>
- FIPS 204: <https://csrc.nist.gov/pubs/fips/204/final>
- FIPS 205: <https://csrc.nist.gov/pubs/fips/205/final>

## Quantum-readiness fact sheet

CISA, NSA and NIST published "Quantum-Readiness: Migration to Post-Quantum Cryptography" on August 21, 2023. It binds no one. It encourages organizations, especially those that support critical infrastructure, to:

1. Set up a quantum-readiness roadmap, led by a project team that includes IT and OT procurement experts and the cybersecurity and privacy risk managers.
2. Build a cryptographic inventory, using discovery tools on network protocols, on assets on end-user systems and servers (including libraries and firmware and software updates), and on the development pipeline. Include when and where quantum-vulnerable cryptography protects the most sensitive data, with estimates of how long that data needs protection.
3. Note that discovery tools may not find cryptography embedded inside products, and ask vendors for lists of embedded cryptography.
4. Feed the inventory into risk assessment, and put high impact systems, industrial control systems and systems with long-term secrecy needs first.
5. Ask vendors for their quantum-readiness roadmaps, and plan contract changes so that new products ship with PQC and older products are upgraded to meet transition timelines.

The fact sheet predates the final NIST standards, so its text treats them as still being written. CISA's PQC initiative page is the hub for its newer guidance.

- Fact sheet page: <https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography>
- CISA PQC initiative: <https://www.cisa.gov/quantum>

## CISA product categories

CISA published "Product Categories for Technologies That Use Post-Quantum Cryptography Standards" on January 23, 2026, in response to Executive Order 14306. The page says CISA will update it regularly, and it showed no later date when we opened it. It is written for products "typically acquired by the federal government." It says to:

1. For categories where PQC-capable products are widely available, buy only PQC-capable products. These are cloud infrastructure and platform services, chat and messaging, web browsers and web servers, and endpoint data-at-rest and full disk encryption. CISA notes these are not fully quantum resistant yet: most have PQC for key agreement but not for signatures and authentication.
2. For categories still transitioning, encourage manufacturers to implement and test PQC for core features and for secondary functions such as software updates. The list includes networking hardware (proxy servers, routers, firewalls, switches and appliances), networking software, storage area networks, identity and certificate software and hardware, operating systems and hypervisors, and databases.

CISA adds that a purchased PQC-capable product may still need non-PQC algorithms for a time for interoperability. The lists exclude operational technology and internet-of-things devices, and they are not exhaustive.

- <https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards>

## Vendor questions

The Australian Signals Directorate's Australian Cyber Security Centre wrote "Post-quantum questions to ask your vendors" with CISA and NSA, published in July 2026 and updated in November 2026. It binds no one. It gives vendor-neutral questions in five stages: locate cryptographic dependencies, assess risk, triage, implement, and communicate. Its points on hybrid are that it is a temporary transition mechanism and that vendors should have a plan to move to PQC-only. Our [buying checklist](buying-checklist.md) uses its questions.

- ASD's ACSC: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
- CISA's copy: <https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors>

## G7 call to action

CISA and the G7 Cyber Security Working Group published "Preparing for the Post-Quantum Era: A Call to Action" on September 3, 2026. It binds no one. It names five priorities, most of them aimed at governments: raise awareness, develop national strategies, advance research and development, build public-private partnerships, and integrate PQC into cybersecurity requirements and procurement. We opened CISA's page, which lists the priorities. The full text is on a French government site that we did not open.

- <https://www.cisa.gov/resources-tools/resources/preparing-post-quantum-era-call-action>

## Where the sources agree

| Step | Sources that say it |
|---|---|
| Inventory cryptography and the products that use it, with make, model and patch level | NSA advisory, fact sheet, EO 14412 (federal agencies), ACSC vendor questions |
| Put long-lived data and internet-facing systems first | NSA advisory, NIST IR 8547, fact sheet |
| Use TLS 1.3 as the baseline and turn on PQC key exchange where it exists | NSA advisory, NIST IR 8547 |
| Treat firmware signing and hardware roots of trust as the hard part | NSA advisory and press release, NSA CNSA 2.0 FAQ, ACSC vendor questions |
| Ask vendors for roadmaps and dates | Fact sheet, ACSC vendor questions, NSA advisory |
| Write PQC into purchases and contracts | Fact sheet, CISA product categories, NSA press release and CNSA 2.0 FAQ, G7 call to action |
| Plan to replace what cannot be upgraded | NSA advisory, NIST IR 8547, NSA CNSA 2.0 FAQ |

They differ on hybrid. NIST calls hybrid ML-KEM key exchange in TLS a practical near-term path, and the NSA advisory says how to configure one if you need it. NSA's FAQ does not require it for national security systems and warns against treating a hybrid label as proof. The ACSC list treats it as temporary. None of them tells a commercial buyer to avoid it.

For the order we recommend, see [where to start](where-to-start.md). For the dates, see [deadlines](deadlines.md).
