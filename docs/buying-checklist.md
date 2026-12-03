# Buying checklist

Use this before you buy, renew or extend support on anything that encrypts traffic, stores keys or signs firmware. Ask the questions in writing and keep the answers with the purchase record. Ask for the release number, the document that describes the feature, and the date.

The two tests behind these questions are in [reading vendor claims](reading-vendor-claims.md). The questions follow the vendor-neutral list that the Australian Cyber Security Centre, CISA and NSA published in July 2026 and updated in November 2026, adjusted for people who buy hardware. That list is worth reading in full: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>.

Ask by model and part number, not by product family. A feature on one model does not carry across a family.

## Key exchange

| Question | What a good answer looks like |
|---|---|
| On which interfaces do you support ML-KEM or hybrid ML-KEM, and from which release? Name VPN, web management, data-plane TLS, SSH, backup and replication traffic separately. | A list by interface with release numbers, all generally available. Preview or "roadmap" does not count. |
| Is it the final ML-KEM (FIPS 203) or a pre-standard Kyber? Which hybrid groups? | Final ML-KEM. For TLS, X25519MLKEM768 or another group named in RFC 10024. A pre-standard version needs a dated update to the final one. |
| Is it on by default, and what happens when the other side does not support it? | The answer says whether the product falls back to classical key exchange, and whether you can turn that fallback off. A fallback you cannot control means recorded traffic is still exposed. |
| Is PQC included in the license you are buying? | Yes, with no extra fee or premium tier. |

## FIPS 140-3

| Question | What a good answer looks like |
|---|---|
| Is the module FIPS 140-3 validated, and does the validated configuration include ML-KEM and ML-DSA? | A certificate number you can look up in the NIST validated-modules search, with ML-KEM or ML-DSA listed in the Security Policy against algorithm validation numbers. |
| Can PQC run while the product is in FIPS mode? | Yes, on a named release. Several vendors in our [list](../README.md) say they cannot yet. |
| If PQC is not in the certificate, when will it be? | A date, or an honest "not yet." |

Why the Security Policy matters: NIST's FIPS 140-3 Implementation Guidance (C.B, August 19, 2026 revision) says an algorithm implementation inside a module that has not been tested through the Cryptographic Algorithm Validation Program (CAVP) "shall not be used in an approved mode of operation," except where specific provisions are met, and that an untested algorithm is listed as non-approved in the Security Policy. A product can be in FIPS mode for AES and SHA and still run an ML-KEM that was never tested. That is our reading of the guidance. We found no source that states it in one sentence, so check the certificate yourself.

## Upgrade path

| Question | What a good answer looks like |
|---|---|
| Can the algorithms be changed by a firmware or software update, with no hardware change? | Yes, delivered through normal supported releases, with a statement of how long those releases continue. |
| Which algorithm signs your firmware, and what protects the boot chain? Can both be updated without replacing hardware? | A named algorithm (for example LMS, XMSS or ML-DSA) and a clear yes or no on updating it. NSA warns that firmware signatures and hardware roots of trust "may be difficult or impossible to update after acquisition." |
| Does the device have enough processor and memory headroom for larger keys and signatures? | A specific answer for the model. NSA's FAQ asks buyers to look for "sufficient memory and processing power" to run new algorithms by software update. |
| How will you tell us when cryptography changes, and how and when do you plan to drop the classical half of a hybrid? | Security advisories or release notes, and a dated plan to go to PQC-only. |

## Performance

| Question | What a good answer looks like |
|---|---|
| Does a crypto chip or the general CPU run ML-KEM and ML-DSA on this model? | A direct answer by model. If the CPU does it, expect slower tunnel setup and rekey. |
| What is the measured rate with PQC on: new tunnels, rekeys, new TLS connections, and throughput? | Numbers, for your model, at connection counts like yours. "No impact" with no test behind it is a red flag. |
| What changes in packet and certificate size, and what do we need to adjust? | A specific note on MTU, fragmentation and certificate chain size. |

## Lifecycle

| Question | What a good answer looks like |
|---|---|
| Which models, hardware generations and software versions cannot be upgraded and need new hardware or are already end of life? | A list by model and part number. Get it in writing before you renew. |
| What are the end-of-sale and end-of-support dates for this model and for the release that carries PQC? | Dates that run past your planned service life. If support ends before 2031, compare against the [deadlines](deadlines.md). |
| Which release is the first with PQC for the models I own, and when? | A release number and a date, written into the quote or contract. |

## What to do with the answers

Mark each answer green (shipping and documented), amber (dated commitment) or red (no answer, no date or needs new hardware). Anything red on the key-exchange or upgrade-path questions, for gear you plan to keep past 2030, is a reason to change the purchase, shorten the term or add an exit.

The vendor list names these common concerns in vendor responses. Treat them as signs of a weak answer: "limited visibility of cryptographic use," "reliance on general assurances," "unclear or deferred PQC transition timelines," "use of proprietary or opaque cryptography," "treatment of PQC as an optional or premium function," "over-reliance on compensating security controls," and "lack of governance or ownership."

If you already own the gear, use the same questions at renewal, and run the [inventory](inventory.md) first so you know what to ask about.

## Sources

Sources checked December 3, 2026.

- ASD's ACSC, CISA and NSA, "Post-quantum questions to ask your vendors," published July 2026, updated November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
- NIST, FIPS 140-3 Implementation Guidance, August 19, 2026 revision (IG C.B): <https://csrc.nist.gov/csrc/media/Projects/cryptographic-module-validation-program/documents/fips%20140-3/Archived/FIPS%20140-3%20IG%20%5B2026-08-19%5D.pdf>. NIST's announcements page notes later revisions: <https://csrc.nist.gov/Projects/cryptographic-module-validation-program/fips-140-3-ig-announcements>
- NIST CMVP, validated modules search: <https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search>
- NSA, "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems," December 2, 2026: <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/>
- NSA, "CNSA 2.0 and Quantum Computing FAQ," October 2026: <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>
- IETF, RFC 10024 (TLS 1.3 hybrid key agreement), August 2026: <https://www.rfc-editor.org/info/rfc10024>
