# Where to start

If your boss read about the December 2, 2026 news and asked what you are doing about it, this page is the answer. It puts the work in order. The first two steps matter most, and you can start them this month.

## What quantum breaks and what it does not

A large enough quantum computer would break the public-key algorithms that set up almost every secure connection today: RSA, elliptic-curve Diffie-Hellman (ECDH), the elliptic-curve signature algorithm (ECDSA) and finite-field Diffie-Hellman. NSA's CNSA 2.0 advisory says a cryptanalytically relevant quantum computer "would break public-key systems still used today," and that the new rules "effectively deprecate" RSA, Diffie-Hellman and elliptic-curve cryptography.

It does not break everything. The symmetric algorithms that encrypt the bulk of your data, AES with 256-bit keys, and the SHA-384 and SHA-512 hashes, are still on NSA's approved list for the post-quantum era. The weak point is the handshake that negotiates the key, not the cipher that uses it. A connection with AES-256 and a classical key exchange is still exposed. See [reading vendor claims](reading-vendor-claims.md).

The replacements are the NIST standards ML-KEM (FIPS 203) for key exchange and ML-DSA (FIPS 204) for signatures. See the terms list in the [README](../README.md).

## Why the order matters: harvest now, decrypt later

An attacker does not need a quantum computer today to benefit from one later. NSA's December 2, 2026 press release says "adversaries are already collecting encrypted information to decrypt once the capabilities become available." Traffic recorded now can be decrypted then.

That makes the key exchange the first problem. If a session key was agreed with a classical algorithm, anyone holding a recording of the session can recover the key once the quantum computer exists. How long your data has to stay secret decides how soon this matters. Ten-year records, health data, source code, legal files and anything under a long retention rule are the worry.

Signatures are different. A forged signature has to be made while the quantum computer exists, so signature migration can follow once key exchange is covered. The exception is firmware and hardware roots of trust, which come third below.

## The order

**1. Key exchange on internet-facing VPN and TLS.**
Anything an outsider can record: remote-access and site-to-site VPNs, web servers, load balancers, reverse proxies, mail gateways, SSH jump hosts. Configure TLS 1.3 and turn on a hybrid ML-KEM group where the product offers one. X25519MLKEM768 is the common TLS choice and is defined in RFC 10024 (August 2026). SSH has a published hybrid, mlkem768x25519-sha256 (RFC 10042, an Informational RFC, not a standards-track one), which OpenSSH has used by default since version 10.0. For IPsec, IKEv2 can carry an extra key exchange under RFC 9370; the ML-KEM profile for it was still an IETF draft in the RFC Editor queue on December 3, 2026, so ask each vendor which draft or version it implements. If a product has no option, that is a finding to take to the vendor.

**2. Data in transit to the cloud, backup and replication.**
The links that carry a copy of everything: site-to-cloud tunnels, backup to a repository or vendor cloud, storage replication, database replication, and SaaS exports. Backup and replication traffic is high value because it is a complete copy and it stays on the wire for hours. Several backup and storage vendors document that PQC and FIPS mode cannot run together yet, so check before you turn on both. The [vendor list](../README.md#vendors) records what each vendor has published.

**3. Long-lived hardware purchases.**
Anything you will still run in 2031 or later, and anything you are about to buy or renew. The problem here is firmware signing and hardware roots of trust, which can be locked in for the life of the device. NSA's press release warns that these "may be difficult or impossible to update after acquisition" and that failing to require quantum-resistant protections at purchase could "require costly hardware replacement." Ask the questions in the [buying checklist](buying-checklist.md) before you sign.

**4. PKI and certificates.**
Your internal certificate authority, the certificates it issues, code signing, and smart-card and token programs. Replacing a root of trust takes years and touches everything, so inventory it and write the plan now, even though the signature algorithms are not the first exposure. NSA's advisory says to stand up PQC-capable certificate authorities and reissue certificates that rely on deprecated algorithms.

**5. Everything internal.**
East-west traffic, internal applications, management interfaces, Wi-Fi and device identity. Fold these into normal refresh cycles. Do not hold the first four steps for them.

Before any of this, you need a list of what you own. That is [the inventory guide](inventory.md).

## What the lattice finding changes

On November 16, 2026, Anthropic shared a set of mathematical results on lattice cryptography with outside cryptographers. The most prominent is a quantum algorithm against some of the math behind ML-KEM and ML-DSA. The Cryptography Incident Review Group (CIRG), an independent group of cryptographers, published an assessment. Its conclusion: "the reported attack falls far short of compromising the current NIST standards." The attack needs large-scale quantum computation, costs far more than earlier attacks at ML-KEM and ML-DSA sizes, and the gain is asymptotic. CIRG also says it is "reasonable to expect that the attack will be improved."

NSA, CISA and the Office of the National Cyber Director said in their joint statement that recent advances "do not present an immediate and widespread threat" to current cryptography.

CIRG's advice is to keep migrating, because waiting leaves you on algorithms that break with far fewer quantum resources. It adds three points that shape your purchases:

- Choose the highest security level each product supports (ML-KEM-1024 over ML-KEM-512, for example).
- Prefer hybrids, which combine ML-KEM with a scheme on different math, so one flaw does not expose the session.
- Design so that algorithms can be replaced quickly.

Hybrid has trade-offs. NSA does not require hybrids for national security systems and warns that something marketed as hybrid is not automatically quantum resistant. The Australian Cyber Security Centre, with CISA and NSA, treats hybrid as a transition step with a plan to move to PQC-only. For most commercial buyers the hedge is still worth having: a hybrid key exchange protects you if either half holds, and a product that can change algorithms by update protects you if the standards change. That second property, crypto-agility, is the one to buy for.

## A plan you can show your boss

1. Inventory: list models, firmware versions and the cryptography in use (see [inventory](inventory.md)).
2. Match the list against the vendor data in this repository. Each item gets one answer: ready, enable, update, replace or unknown.
3. Turn on hybrid key exchange where it already exists, internet-facing first.
4. Put the [buying checklist](buying-checklist.md) into every purchase and renewal now.
5. Ask the vendors with no public position for a dated answer.
6. Review the list when a vendor ships a release, and at least once a quarter.

## Sources

Sources checked December 3, 2026.

- NSA, "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems," December 2, 2026: <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/>
- NSA, "Immediate Actions to Push Toward Post-Quantum" (advisory): <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF>
- NSA, "Announcing the Commercial National Security Algorithm Suite 2.0": <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF>
- NSA, "CNSA 2.0 and Quantum Computing FAQ," October 2026 (hybrid solutions section): <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>
- IETF, RFC 10024, "Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3," August 2026: <https://www.rfc-editor.org/info/rfc10024>
- IETF, RFC 10042, "Post-Quantum/Traditional Hybrid Key Exchange with the Module-Lattice-Based Key-Encapsulation Mechanism for Use in SSH," August 2026: <https://www.rfc-editor.org/info/rfc10042>
- IETF, RFC 9370, "Multiple Key Exchanges in IKEv2," May 2023: <https://datatracker.ietf.org/doc/rfc9370/>
- OpenSSH release notes, version 10.0, April 9, 2025: <https://www.openssh.org/releasenotes.html>
- NIST IR 8547, "Transition to Post-Quantum Cryptography Standards" (final, October 2026), on harvest now, decrypt later and on key establishment as the priority in TLS and IKE: <https://csrc.nist.gov/pubs/ir/8547/final>
- CIRG, "Initial Assessment of Anthropic's Findings on Lattice Cryptography": <https://cirg.org/statements/1/>
- ONCD, NSA and CISA, joint statement, December 2, 2026: <https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities>
- ASD's ACSC, CISA and NSA, "Post-quantum questions to ask your vendors," published July 2026, updated November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
