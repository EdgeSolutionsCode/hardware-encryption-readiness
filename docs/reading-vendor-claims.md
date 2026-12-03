# Reading vendor claims

Two tests decide whether a product is ready for post-quantum cryptography (PQC). Apply them to every claim before you believe it. The public sources behind them are linked at the end.

## Test 1: where do the session keys come from?

A product is post-quantum ready for confidentiality only if its session keys come from a post-quantum key-encapsulation mechanism (KEM). That means ML-KEM on its own, or a hybrid that pairs ML-KEM with a classical exchange such as X25519. If the keys come from RSA, ECDH or finite-field Diffie-Hellman, the product is not ready, however strong the cipher that uses them.

The reason is in the public standards. NIST IR 8547 lists RSA, ECDSA, EdDSA, finite-field Diffie-Hellman and elliptic-curve Diffie-Hellman as vulnerable to Shor's algorithm on a cryptanalytically relevant quantum computer. AES is not on that list. A tunnel that negotiates its key with ECDH and then encrypts with AES-256 can be recorded now and opened later, because the attacker attacks the key agreement and never touches the cipher. See [where to start](where-to-start.md) for harvest now, decrypt later.

So "quantum-safe AES-256" over a classical key exchange is not ready.

### Wording to question

| What the vendor says | What to ask |
|---|---|
| "Quantum-safe" or "quantum-resistant encryption" | Which algorithm sets up the session key, and is it ML-KEM? |
| "AES-256 encryption" | The cipher is not the question. What negotiates the key? |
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

Post-quantum algorithms are different work from the classical algorithms that crypto hardware was built for. If a product runs them in software on a general-purpose CPU instead of in its crypto hardware, that part of its performance can drop. Ask where the math runs, and ask for the rate with PQC turned on.

Vendors have published a few figures. They differ because the math runs in different places:

- On a general-purpose CPU the cost is small. Microsoft's Windows TLS 1.3 and post-quantum FAQ (updated September 28, 2026) says X25519MLKEM768 against X25519 is "about a 3%-6% latency delta and less than 1% CPU hit" on Azure Linux with nginx, OpenSSL and SymCrypt, with similar results for the Windows Server 2025 kernel TLS stack (https.sys). Microsoft adds that it will publish more numbers. Cloudflare likewise reports that ML-KEM is typically faster than X25519 on the CPU (March 2024).
- The same math can cost much more on a device whose crypto hardware does not do it. A NetScaler consultant's post (August 18, 2026) says the SSL chips in NetScaler's hardware appliances do not support ML-KEM, so the handshake moves to the CPU, and that Citrix's internal benchmarks under heavy load reached a CPU overhead of about 25% compared with traffic without PQC. That is secondhand. The 25% figure appears only in that post, not in a Citrix publication, and Citrix's own TLS best-practices paper (Q3 2026) shows how to enable the hybrid group without giving a performance figure.
- Fortinet documents the mechanism for IPsec. Its FortiOS 8.0.3 hardware acceleration guide says the FortiGate CPU applies ML-KEM and ML-DSA during IKE tunnel setup, that this "introduces a per-negotiation delay that can reduce tunnel setup and rekey performance," and that once the tunnel is up, traffic encryption "is fully offloaded by NP processors." It gives no numbers.
- Size is a separate cost. A hybrid key share adds about 1.2 kB to the first handshake message, which can split it across packets and break older devices (Cloudflare, 2023). ML-DSA signatures and public keys are much larger than ECDSA or Ed25519 equivalents, and Cloudflare estimates that switching a certificate chain to ML-DSA-44 adds about 15 kB per handshake (October 2025).

Read together, the effect depends on the product. Tests on general-purpose servers show a small cost. Appliances built around crypto hardware can pay more, because the handshake falls to a general CPU while the offload hardware sits idle for that step. Expect the cost in tunnel setup and rekey rates, new-connection rates, handshakes that must be terminated and re-created (for example TLS inspection), and links that fail on larger packets. Bulk encryption of established sessions on offload hardware is the part least likely to suffer. None of the sources listed below gives handshake-rate numbers published by a firewall vendor. One sponsored third-party article about Fortinet (Security Boulevard, May 27, 2026) says a standard ML-KEM tunnel "causes roughly a 10% degradation in the initial tunnel setup rate"; Fortinet's own pages give no figure. Whether other vendors behave like the ones that document it is not known.

What to do with that: PQC can reduce handshake and rekey rates on gear whose crypto hardware does not support it. Ask for measured rates with PQC enabled, on the model you will buy, at your connection and tunnel counts. A vendor that cannot give them has not tested it.

## Other signs in a vendor answer

The Australian Cyber Security Centre, CISA and NSA published a list of vendor questions in July 2026 (updated November 2026). It lists these common concerns in vendor responses: "limited visibility of cryptographic use," "reliance on general assurances," "unclear or deferred PQC transition timelines," "use of proprietary or opaque cryptography," "treatment of PQC as an optional or premium function," "over-reliance on compensating security controls," and "lack of governance or ownership."

CISA's product-category list (January 23, 2026) puts networking hardware such as firewalls, routers and switches in the group of products still "transitioning" to PQC, not the group where PQC-capable products are widely available. Expect uneven answers from network vendors, and check the exact model.

## Sources

Sources checked December 3, 2026.

- NIST IR 8547, final, October 2026: <https://csrc.nist.gov/pubs/ir/8547/final>
- NSA, "CNSA 2.0 and Quantum Computing FAQ," October 2026 (full and partial quantum resistance; hybrid solutions): <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF>
- Microsoft, "Windows, TLS 1.3 and Post Quantum Crypto FAQ," updated September 28, 2026 (question 23): <https://techcommunity.microsoft.com/blog/post-quantum-crypto-tech-blog/windows-tls-1-3-and-post-quantum-crypto-faq/4556389>
- Julian Jakob, "NetScaler - Performance Impact for Post-Quantum Cryptography (PQC)," August 18, 2026 (independent consultant; source of the 25% figure): <https://www.julianjakob.com/netscaler-performance-impact-for-post-quantum-cryptography-pqc/>
- Citrix Community, "Networking SSL/TLS Best Practices (Q3 2026 Edition)" (no performance figure): <https://community.citrix.com/tech-zone/build/tech-papers/networking-tls-best-practices-2026/>
- Cloudflare, "The state of the post-quantum Internet," March 5, 2024: <https://blog.cloudflare.com/pq-2024/>
- Cloudflare, "Post-quantum to origins," September 29, 2023: <https://blog.cloudflare.com/post-quantum-to-origins/>
- Cloudflare, "State of the post-quantum Internet in 2025," October 28, 2025: <https://blog.cloudflare.com/pq-2025/>
- Fortinet, FortiOS 8.0.3 Hardware Acceleration guide, section "Post-Quantum readiness and NP processors": <https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/560489c6-e8ee-11f1-831c-8acd96f18539/fortios-hardware-acceleration-803.pdf>
- Tom Hollingsworth, "Facing Quantum Uncertainty with Fortinet," Security Boulevard, May 27, 2026 (sponsored third-party article; source of the 10% figure): <https://securityboulevard.com/2026/05/facing-quantum-uncertainty-with-fortinet/>
- Tenable, plugin 277653, "Remote Services Using Post-Quantum Ciphers": <https://www.tenable.com/plugins/nessus/277653>
- nmap, `ssl-enum-ciphers`: <https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html>; `ssh2-enum-algos`: <https://nmap.org/nsedoc/scripts/ssh2-enum-algos.html>
- ASD's ACSC, CISA and NSA, "Post-quantum questions to ask your vendors," published July 2026, updated November 2026: <https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors>
- CISA, "Product Categories for Technologies That Use Post-Quantum Cryptography Standards," January 23, 2026: <https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards>
