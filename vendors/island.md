# Island

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: The Island enterprise browser.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/island.csv](../data/vendors/island.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### Island Enterprise Browser

- **TLS**. Default not stated. FIPS behavior not stated. Hybrid not stated. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Treat as unverified: ask Island which key-exchange group (for example X25519MLKEM768) its browser negotiates, then verify with a PQ-capable TLS test site.
  **Claim check:** Island's blog says 'native support for ... post-quantum cryptography'. It names no algorithm, KEM, hybrid group or browser version.
  Vendor's wording: Unspecified 'post-quantum cryptography' (algorithm not named by vendor)
  Notes: Vendor blog (Introducing Island Enterprise Network: The Perfect Packet for Modern SASE, by Idan Kestenboum) says Island Enterprise Browser is 'Built on Chromium with native support for IPv6, TLS 1.3, HTTP/3, and post-quantum cryptography.' Marketing-level claim: no algorithm, no hybrid statement, no X25519MLKEM768 mention, no minimum browser version, no admin toggle. General availability is the vendor's present-tense claim and is not confirmed by Island release notes. Crypto agility is an inference: the software client is updated with Chromium rebases. The software-update upgrade path is also an inference: the vendor names no release or setting, and no public release notes or admin guide were found. The sentence is the only Island-specific PQC claim and shows no KEM, hybrid group or key-establishment method, so post-quantum key exchange is not confirmed. Browser is a pure software package; vendor states nothing about hardware offload; no performance figure published.
  [Source, vendor announcement](https://www.island.io/blog/island-enterprise-network-sase)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Island Digital Experience (DEX) / traffic visibility

- **Crypto inventory**. Announced (December 2, 2026). How to get it: not stated.
  What to do: Ask Island whether per-connection TLS/key-exchange reporting is shipping and in which product; blog wording is generic.
  **Claim check:** Blog lists TLS key-exchange visibility as something the approach enables but names no shipping Island product feature (DEX page mentions only a TLS handshake timeline).
  Vendor's wording: TLS version, cipher suite, key exchange (visibility only)
  Notes: Detects/inventories crypto in other systems, not PQC in the product itself. Blog lists as a capability of the endpoint-anchored approach: 'Show the cryptography behind every connection: TLS version, cipher suite, key exchange.' Not tied to a named, shipping Island product feature; DEX page (https://www.island.io/product/network/digital-experience) only mentions a TLS handshake timeline.
  [Source, vendor announcement](https://www.island.io/blog/the-post-quantum-scare-is-a-warning-for-break-and-inspect)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **Island Enterprise Browser**: documentation.island.io redirects to the management.island.io sign-in page. Public pages say only 'Built on a Chromium-based browser' (https://www.island.io/product/enterprise-browser) with no Chromium version. Island's admin knowledge base is behind the sign-in, so its release notes and any PostQuantumKeyAgreementEnabled-style policy are not public. [Source, customer support portal](https://documentation.island.io)
- **Island Management Console**: Island's admin console and knowledge base are login-gated at https://management.island.io/. No public PQC statement for console or API TLS was found on the product-support page or in the homepage navigation. [Source, vendor docs](https://www.island.io/product-support)
- **Island Private Access (ZTNA)**: ZTNA page mentions 'outbound-only tunnels to Island Cloud' and mutual TLS client certificates; no PQC, quantum, FIPS statement. Related blog (Island Enterprise Network, May 11, 2026) says WireGuard-based tunneling for Island Desktop; stock WireGuard uses classical Curve25519, so any PQC would need an Island-specific add-on that is not documented publicly. [Source, vendor docs](https://www.island.io/product/network/zero-trust-network-access)
- **Island Enterprise Network / Island Global Network**: Blog lists 'IPsec tunnels for site-level coverage without endpoint changes' and WireGuard-based transport; no IKEv2 PQC (RFC 9370 / ML-KEM) statement anywhere found. [Source, vendor announcement](https://www.island.io/blog/island-enterprise-network-sase)
- **Island Desktop**: Page mentions 'URL filtering and SSL inspection for traffic outside the browser'; no PQC, TLS version or FIPS statement. WireGuard transport per Island Enterprise Network blog. [Source, vendor docs](https://www.island.io/product/enterprise-desktop)
- **Island Secure Web Gateway (SWG)**: Page: 'SSL/TLS inspection decided per destination and your choice of the Island Root CA or your own certificate authority'; inspection mostly at point of use in the browser before encryption. No statement on how hybrid PQ key exchange is handled when the cloud gateway inspects traffic. Island blog Dec 2, 2026 (https://www.island.io/blog/the-post-quantum-scare-is-a-warning-for-break-and-inspect, Yogev Shaban) argues PQC will make break-and-inspect costlier but makes no claim about Island product PQC status. [Source, vendor docs](https://www.island.io/product/network/secure-web-gateway)
- **Island Password Manager**: FAQ: 'Secrets are encrypted client-side with AES-256 before they ever leave the device.' No key-wrapping/exchange algorithm named; no PQC or FIPS statement. Only AES-256 at rest is stated; the vendor shows no ML-KEM key wrapping, so the post-quantum key exchange status is unknown (AES-256 alone does not make key exchange post-quantum). [Source, vendor docs](https://www.island.io/product/password-manager)
- **Island Enterprise AI (AI Gateway / MCP Gateway / Vault)**: The AI Gateway page mentions credentials 'encrypted' in Island Vault; no PQC, TLS or FIPS statement. [Source, vendor docs](https://www.island.io/product/ai/ai-gateway)
- **Island Browser Extension / Remote Browser Isolation / SaaS API Protection (CASB)**: The Island Browser Extension, Remote Browser Isolation and SaaS API Protection product pages have no quantum, PQC, ML-KEM or FIPS text, and no Island statement on PQC was found on the homepage or in the Island blog posts for these three products. [Source, vendor docs](https://www.island.io/)
- **Island Enterprise Browser (FIPS 140 validation)**: The NIST CMVP validated-modules list has no active certificate for vendor 'Island'. Island's FedRAMP 'In Process' press release (March 3, 2026, https://www.island.io/press/island-achieves-fedramp-r-in-process-status-progressing-toward-fedramp-high) has no FIPS/PQC text. [Source, third party](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules)
