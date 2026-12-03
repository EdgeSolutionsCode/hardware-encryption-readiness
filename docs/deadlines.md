# Deadlines that apply

These are the dates set by U.S. government bodies, each with the page it comes from. We list only dates we confirmed on the issuing body's own page. Where a source did not give a date, we say so instead of filling one in.

Most of these dates bind federal agencies, federal contractors and national security systems. They do not bind a private company directly. They still matter to you, because they set the dates vendors build to and what federal buyers will ask for. See [Who this affects](#who-this-affects).

## Summary

| Date | What happens | Who it binds | Source |
|---|---|---|---|
| January 1, 2027 | CNSA 2.0 algorithms required in all new national security system acquisitions | National security systems and their vendors | [NSA FAQ](#sources) |
| January 2, 2030 | Agencies required to support TLS 1.3 | Federal agencies | [NIST IR 8547](#sources), citing OMB M-26-15 |
| December 31, 2030 | Federal high value assets and high impact systems use post-quantum cryptography (PQC) for key establishment | Federal civilian agencies | [EO 14412](#sources) |
| December 31, 2030 | National security system equipment that cannot support CNSA 2.0 must be phased out, unless excepted | National security systems | [NSA FAQ](#sources) |
| December 31, 2030 | Proposed FAR requirement for covered contractors to comply with NIST FIPS, including PQC algorithms | Federal contractors, once a rule is final | [EO 14412](#sources) |
| After 2030 | NIST deprecates RSA, ECDSA, EdDSA, Diffie-Hellman and elliptic-curve key establishment | NIST standards and guidelines | [NIST IR 8547](#sources) |
| December 31, 2031 | Federal high value assets and high impact systems use PQC for digital signatures | Federal civilian agencies | [EO 14412](#sources) |
| December 31, 2031 | CNSA 2.0 algorithms mandated for full quantum resistance, unless noted otherwise | National security systems | [NSA FAQ](#sources) |
| After 2035 | NIST disallows quantum-vulnerable public-key cryptography | NIST standards and guidelines | [NIST IR 8547](#sources) |
| 2035 | Goal for all national security systems to be quantum resistant | National security systems | [NSA FAQ](#sources) |

## Executive Order 14412

"Securing the Nation Against Advanced Cryptographic Attacks," Executive Order 14412, was signed on June 22, 2026.

Section 4(b) tells federal agencies to move their high value assets (HVAs) and high impact systems to PQC:

- Key establishment by December 31, 2030.
- Digital signatures by December 31, 2031.

Both dates cover only HVAs and high impact systems, not every federal system. National security systems are covered by separate NSA policy (below), and NSA says the order's dates do not change that policy.

Section 6(c) tells the Federal Acquisition Regulatory Council (FAR Council) to publish a proposed rule, within 180 days of the order, requiring covered contractors to comply by December 31, 2030 with NIST's FIPS, "including all applicable FIPS incorporating PQC compliant algorithms." A proposed rule is not a requirement. It binds contractors only if and when a final rule is issued. We have not confirmed that the proposed rule has been published.

## NSA CNSA 2.0 for national security systems

The Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) is NSA's list of approved algorithms for national security systems (NSS). It picks ML-KEM-1024 for key establishment, ML-DSA-87 for signatures, AES with 256-bit keys, and SHA-384 or SHA-512. LMS and XMSS are allowed for firmware and software signing.

NSA's CNSA 2.0 FAQ (version 2.2, October 2026) gives these dates, citing CNSS Policy 15:

- **January 1, 2027:** CNSA 2.0 algorithms are required in all new NSS acquisitions.
- **December 31, 2030:** NSS equipment and services that cannot support CNSA 2.0 must be phased out unless granted an exception.
- **December 31, 2031:** CNSA 2.0 algorithms are mandated for use, unless otherwise noted, to reach full quantum resistance.
- **2035:** The overall goal for NSS under National Security Memorandum 10.

An earlier NSA advisory listed separate dates for each equipment category (networking equipment, operating systems, web servers and so on). The current FAQ does not repeat that table, so we do not either. If you need category dates, ask the NSS program office that governs your system.

## NIST IR 8547

NIST Internal Report 8547, "Transition to Post-Quantum Cryptography Standards," was published in final form in October 2026. It replaces the November 2024 draft.

It says NIST will deprecate quantum-vulnerable public-key cryptography after 2030 and disallow it under NIST standards and guidelines after 2035. This covers RSA, ECDSA, EdDSA, finite-field and elliptic-curve Diffie-Hellman. The final report does not split the dates by security strength the way the draft did.

NIST says this window does not change the earlier deadlines for federal HVAs and high impact systems under EO 14412.

## December 2, 2026 statements

Three statements came out on December 2, 2026. None of them sets a new date.

- NSA published an advisory, "Immediate Actions to Push Toward Post-Quantum," and a press release telling NSS owners, operators and vendors to "immediately accelerate the transition to post-quantum cryptography." The advisory orders its actions starting with an inventory of where cryptography is used, then TLS 1.3 and PQC settings, PKI and certificates, software and firmware updates, and containing what cannot be upgraded. It ties the work to EO 14412.
- NSA, CISA and the Office of the National Cyber Director issued a joint statement. It says recent AI advances "do not present an immediate and widespread threat" to current cryptography, and that industry and government need to "expeditiously upgrade" digital infrastructure.
- Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle issued a joint statement supporting the government's guidance to move to the algorithms in the NIST PQC standards "as soon as possible." This is an industry statement, not a government requirement.

## Who this affects

| You are | What binds you directly | What reaches you anyway |
|---|---|---|
| A federal civilian agency | EO 14412 dates for HVAs and high impact systems | |
| An owner or operator of national security systems | CNSA 2.0 dates in CNSS Policy 15 | |
| A federal contractor | A final FAR rule, if one is issued, with a December 31, 2030 date | Customer contract terms may ask for it sooner |
| Anyone else | Nothing in these documents | Vendors build to the federal dates, and customers and auditors ask the same questions |

The last row is our reading, not a quote from any source. The federal dates tell vendors when to ship PQC and when to stop selling gear that cannot support it. A private company that buys from those vendors, or sells to federal customers, will see the same product roadmaps and the same procurement questions. NSA's press release says: "Failing to implement quantum-resistant protections during acquisition could create persistent vulnerabilities and require costly hardware replacement."

## What we left out

- Per-category CNSA 2.0 dates (see above): not confirmed as current.
- A calendar date for the proposed FAR rule: the order says "within 180 days," and we have not seen the rule.
- Dates from other countries. The Australian Signals Directorate's vendor questions use 2030 as a planning milestone for Australian readers; we have not checked other governments' timelines.

## Sources

Sources checked December 3, 2026.

- Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks," June 22, 2026: <https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/>
- NSA, "CNSA 2.0 and Quantum Computing FAQ," October 2026: <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>
- NIST IR 8547, "Transition to Post-Quantum Cryptography Standards" (final, October 2026): <https://csrc.nist.gov/pubs/ir/8547/final>
- NSA press release, "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems," December 2, 2026: <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/>
- NSA advisory, "Immediate Actions to Push Toward Post-Quantum": <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF>
- ONCD, NSA and CISA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities," December 2, 2026: <https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities>
- Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle, "Joint statement on transition to post-quantum cryptography," December 2, 2026: <https://www.anthropic.com/news/joint-statement-post-quantum-cryptography>
- Australian Signals Directorate's Australian Cyber Security Centre, CISA and NSA, "Post-quantum questions to ask your vendors," published July 2026, updated November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
