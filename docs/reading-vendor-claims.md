# Reading vendor claims

Two tests decide whether a product is ready for post-quantum cryptography (PQC). Apply them to every claim before you believe it. Both tests come from Edge's networking chief architect. The public sources behind them are linked below.

## Test 1: where do the session keys come from?

A product is post-quantum ready for confidentiality only if its session keys come from a post-quantum key-encapsulation mechanism (KEM). That means ML-KEM on its own, or a hybrid that pairs ML-KEM with a classical exchange such as X25519. If the keys come from RSA, ECDH or finite-field Diffie-Hellman, the product is not ready, however strong the cipher that uses them.

The reason is in the public standards. NIST IR 8547 lists RSA, ECDSA, EdDSA, finite-field Diffie-Hellman and elliptic-curve Diffie-Hellman as vulnerable to Shor's algorithm on a cryptanalytically relevant quantum computer. AES is not on that list. A tunnel that agrees its key with ECDH and then encrypts with AES-256 can be recorded now and opened later, because the attacker attacks the key agreement and never touches the cipher. See [where to start](where-to-start.md) for harvest now, decrypt later.

So "quantum-safe AES-256" over a classical key exchange is not ready.

### Wording to question

| What the vendor says | What to ask |
|---|---|
| "Quantum-safe" or "quantum-resistant encryption" | Which algorithm sets up the session key, and is it ML-KEM? |
| "AES-256 encryption" | The cipher is not the question. What agrees the key? |
| "Supports ML-DSA" or "PQC signatures" | Signatures prove who signed. They do not protect recorded traffic. Is there an ML-KEM key exchange too? |
| "Quantum-resistant firmware signing" | Good for the device's own update chain. It says nothing about the key exchange on the network side. |
| "Supports Kyber" or "Dilithium" | Those are the pre-standard names. Is it the final ML-KEM and ML-DSA, and can an update move you to them? Pre-standard versions do not interoperate with the standards. |
| "Hybrid" | Which algorithms, on which interfaces, in which release? NSA warns that something marketed as hybrid "does not necessarily make it quantum resistant." |
| "FIPS 140-3 validated" | With PQC on or off? See the [buying checklist](buying-checklist.md). |
| "PQC-ready" | Ready to ship today, or ready to be updated later? Which release? |
| "Fully quantum safe" | NSA's FAQ separates "full QR" from "partial QR": many systems get quantum-resistant encryption before quantum-resistant identity. Ask which parts are covered. |

### Check it yourself where you can

A vendor's data sheet can be wrong or optimistic. For anything that speaks TLS or SSH you can look at what the server offers. See [inventory](inventory.md) for tools. Two cautions from the tools' own documentation:

- The nmap scripts `ssl-enum-ciphers` and `ssh2-enum-algos` document cipher and algorithm listing, but their pages do not mention post-quantum groups. Do not assume an nmap result shows whether a hybrid group is offered.
- Tenable's plugin for post-quantum ciphers reports which services offer them. Its page says Tenable makes no attempt to determine whether the service is actually hardened against a post-quantum attack.

An offered group is not a negotiated group. Confirm what two real endpoints agree on.

## Test 2: does the math run on hardware or on the CPU?

Post-quantum algorithms are different work from the classical algorithms that crypto hardware was built for. If a product runs them in software on a general-purpose CPU instead of in its crypto hardware, that part of its performance can fall sharply. Ask where the math runs, and ask for the rate with PQC turned on.

We looked for public measurements, and what we found is narrower than "performance collapses." We think you should know both what is documented and what is not:

- ML-KEM itself is fast on a general-purpose CPU. Cloudflare reports that ML-KEM, even at its largest size, is typically significantly faster than X25519 (March 2024). The cost is size. A hybrid key share adds about 1.2 kB to the first handshake message, which can split it across packets and break older devices (Cloudflare, 2023).
- Signatures cost more. ML-DSA signatures and public keys are much larger than ECDSA or Ed25519 equivalents, and Cloudflare estimates that switching a certificate chain to ML-DSA-44 adds about 15 kB per handshake (October 2025).
- One firewall vendor documents the hardware question directly. Fortinet's FortiOS 8.0.3 hardware acceleration guide says the FortiGate CPU applies ML-KEM and ML-DSA during IKE tunnel setup, that this "introduces a per-negotiation delay that can reduce tunnel setup and rekey performance," and that once the tunnel is up, traffic encryption "is fully offloaded by NP processors." It gives no numbers.

Read together, the risk is real but sits in specific places: tunnel setup and rekey rates, new-connection rates, handshakes that must be terminated and re-created (for example TLS inspection), and links that fail on larger packets. Steady-state bulk encryption on offload hardware is the part least likely to suffer. We found no public handshake-rate numbers for ASIC-based firewalls, and we cannot say whether other vendors behave like the one that documents it.

What to do with that: ask for measured figures with PQC enabled, on the model you will buy, at your connection and tunnel counts. A vendor that cannot give them has not tested it.

## Other signs in a vendor answer

The Australian Cyber Security Centre, CISA and NSA published a list of vendor questions in November 2026 that also names these concerns in vendor responses: limited visibility of cryptographic use, general assurances in place of specifics, unclear or deferred timelines, proprietary or opaque cryptography, PQC treated as an optional or premium feature, and heavy reliance on compensating controls.

CISA's product-category list (January 23, 2026) puts networking hardware such as firewalls, routers and switches in the group of products still "transitioning" to PQC, not the group where PQC-capable products are widely available. Expect uneven answers from network vendors, and check the exact model.

## Sources

All pages were opened on December 3, 2026.

- NIST IR 8547, final, October 2026: <https://csrc.nist.gov/pubs/ir/8547/final>
- NSA, "CNSA 2.0 and Quantum Computing FAQ," October 2026 (full and partial quantum resistance; hybrid solutions): <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>
- Cloudflare, "The state of the post-quantum Internet," March 5, 2024: <https://blog.cloudflare.com/pq-2024/>
- Cloudflare, "Post-quantum to origins," September 29, 2023: <https://blog.cloudflare.com/post-quantum-to-origins/>
- Cloudflare, "State of the post-quantum Internet in 2025," October 28, 2025: <https://blog.cloudflare.com/pq-2025/>
- Fortinet, FortiOS 8.0.3 Hardware Acceleration guide, section "Post-Quantum readiness and NP processors": <https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/560489c6-e8ee-11f1-831c-8acd96f18539/fortios-hardware-acceleration-803.pdf>
- Tenable, plugin 277653, "Remote Services Using Post-Quantum Ciphers": <https://www.tenable.com/plugins/nessus/277653>
- nmap, `ssl-enum-ciphers`: <https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html>; `ssh2-enum-algos`: <https://nmap.org/nsedoc/scripts/ssh2-enum-algos.html>
- ASD's ACSC, CISA and NSA, "Post-quantum questions to ask your vendors," November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
- CISA, "Product Categories for Technologies That Use Post-Quantum Cryptography Standards," January 23, 2026: <https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards>
