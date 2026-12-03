# Cloudflare

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Application delivery, Network security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/cloudflare.csv](../data/vendors/cloudflare.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### CDN / proxy (all plans)

- **TLS · X25519MLKEM768, X25519Kyber768**. Models: Visitor to Cloudflare edge (inbound TLS 1.3 and HTTP/3). From Chrome 131; Edge 131; Firefox 132; Safari 26. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Keep TLS 1.3 enabled on every zone, then check the TLS Key Exchange card in Analytics \> HTTP Traffic to see how many visitors actually negotiate X25519MLKEM768.
  **Observed:** www.cloudflare.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:45 PM UTC, answered by Cloudflare (A records in Cloudflare's published IPv4 ranges (cloudflare.com/ips-v4)). Matches the claim.
  Vendor's wording: X25519MLKEM768 (hybrid X25519 + ML-KEM-768); X25519Kyber768Draft00 is obsolete
  Notes: Cloudflare's product table marks visitor-to-edge key agreement as supported for proxied hostnames, Workers custom domains, Pages, R2 public buckets, Stream, Images, API Shield and Access self-hosted apps (browser leg). Only TLS 1.3-based protocols qualify; TLS 1.2 clients never get it. The connection is post-quantum only if the visitor's client also offers it. Cloudflare says about 70 percent of browser traffic uses hybrid ML-KEM (Sept 2026). The October 2022 launch post said hybrid key exchange was disabled for websites in FIPS mode; current docs do not repeat or revoke this, so FIPS status is unconfirmed. Offered at no extra cost; the docs name no plan restriction. Requires TLS 1.3 on the zone and a visitor client that offers X25519MLKEM768. The versions shown are the first browser releases that offer it.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/) · [Announcement](https://blog.cloudflare.com/post-quantum-for-all) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/)
- **TLS · X25519MLKEM768**. Models: Cloudflare to origin: key agreement and Automatic Key Exchange. From OpenSSL 3.5.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Confirm your origin web server or load balancer prefers X25519MLKEM768 (for example NGINX built on OpenSSL 3.5+), and put origins that cannot be upgraded behind Cloudflare Tunnel.
  **Claim check:** Cloudflare's July 29, 2026 blog (https://blog.cloudflare.com/post-quantum-authentication-to-origins/) says "fully post-quantum secure TLS to origins is now live and ready to use." The same post says "Adding post-quantum encryption and authentication support to both the authenticating and verifying parties is necessary but not sufficient for full post-quantum security."
  Notes: Automatic key exchange is on for existing zones and on by default for new zones and is available on all plans. Cloudflare scans the origin and prefers X25519MLKEM768 when the origin supports it; otherwise it falls back to classical key agreement. Setting the 'Post-quantum hybrid' compliance requirement makes handshakes fail with a 525 if the origin lacks support; a 'FIPS' requirement advertises only FIPS-approved curves, and the docs do not say whether the hybrid passes that filter. Cloudflare's own figure is that about 15 percent of origins negotiate hybrid ML-KEM (Sept 2026). The Origin Post-Quantum Encryption API is now a no-op. The origin TLS stack must negotiate TLS 1.3 and prefer X25519MLKEM768, using OpenSSL 3.5.0 or equivalent.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/origin-configuration/automatic-key-exchange/) · [Announcement](https://blog.cloudflare.com/automatic-key-exchange-for-origins/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)
- **TLS · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: Cloudflare to origin: ML-DSA authentication (Authenticated Origin Pulls, Custom Origin Trust Store). From OpenSSL 3.5.0. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: If you need PQ authentication to origin, generate ML-DSA certificates with OpenSSL 3.5.0+, upload them to AOP or COTS, and configure the origin to reject classical certificates so a downgrade is not possible.
  **Claim check:** Cloudflare's blog says users can "configure fully post-quantum secure mutually authenticated TLS connections to your origin server" and that adding support to both parties is "necessary but not sufficient for full post-quantum security", adding that "the verifying party must remove trust in quantum-vulnerable authentication mechanisms". Cloudflare's origin documentation says "Cloudflare presenting an ML-DSA certificate only helps if the origin refuses to authenticate connections that use a classical certificate."
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204 seed-only private keys)
  Notes: Cloudflare presents an ML-DSA client certificate (AOP, per-zone and per-hostname) and/or trusts an ML-DSA CA when validating the origin certificate (COTS). Neither the docs nor the changelog put a GA or beta label on this; the product table lists it as supported. AOP is free on all plans; COTS needs Advanced Certificate Manager. Uploading a COTS CA replaces the zone's default public CAs, so public-CA origin certificates stop validating. Expanded-key ML-DSA encodings are rejected. Signatures are pure ML-DSA, not a classical-plus-PQ composite. A KeyUsage enforcement change on June 10, 2026 briefly invalidated some customer certificates and was rolled back. The origin needs a TLS library with ML-DSA, TLS 1.3 to the origin, and Full (strict) mode for Custom Origin Trust Store.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [Announcement](https://blog.cloudflare.com/post-quantum-authentication-to-origins/)

### Cloudflare Tunnel

- **TLS · X25519MLKEM768**. Models: cloudflared connector to Cloudflare edge. From 2022.9.1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update cloudflared to a current release and put origins that cannot negotiate ML-KEM behind a tunnel to get a post-quantum Cloudflare-to-origin hop.
  **Claim check:** Cloudflare recommends Tunnel as the answer to origins without PQ, but only the tunnel hop is PQ; the connection from cloudflared to the application is whatever that application supports, and tunnel authentication is still classical.
  Notes: Current docs say 'All tunnel connections use TLS 1.3 and post-quantum encryption by default.' The product table lists tunnel signatures as 'Not yet', and Cloudflare's July 2026 post says PQ authentication for Tunnel is 'in the works'. Tunnel protects the hop from cloudflared to Cloudflare; the application behind cloudflared is not made post-quantum. The 2022 launch post describes an older Kyber-draft flag and is out of date. No FIPS statement found for cloudflared. Cloudflare's current documentation states no version. The cloudflared --post-quantum flag first shipped in 2022.9.1 and has since become the default.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/cipher-suites/) · [Announcement](https://blog.cloudflare.com/post-quantum-tunnel/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)

### Cloudflare One (Zero Trust)

- **VPN client · X25519MLKEM768**. Models: Cloudflare One Client (formerly WARP) enterprise, MASQUE tunnel. From Windows, macOS, Linux 2025.5.735.1; iOS 1.10; Android 2.4; ChromeOS 2.4. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Deploy a client at or above the minimum versions, confirm the device profile uses the MASQUE tunnel protocol, and set enable\_post\_quantum to true by MDM if you want PQ without silent fallback.
  **Claim check:** Cloudflare's September 24, 2025 blog says the WARP client provides "end-to-end post quantum protection for traffic sent to internal corporate resources". The same post says of the final connection "It will not be PQ if the origin server is not PQ." and "We have not yet upgraded the WARP client to PQ signatures and certificates".
  Vendor's wording: X25519MLKEM768 over MASQUE (TLS 1.3 / HTTP/3)
  Notes: The MDM parameter reference says post-quantum 'requires the MASQUE protocol and is enabled by default on all devices using MASQUE'; MASQUE is the default warp\_tunnel\_protocol. The enable\_post\_quantum flag (true) forces PQ for all tunnel traffic; the September 2025 post says phase 1 allows automatic fallback to classical if PQ negotiation fails, and planned a PQC-only phase 2 for mid-2026 (current status not confirmed). Applies on all Zero Trust plans. The client's tunnel signatures are not post-quantum ('Not yet'). Same post says the client sits inside Cloudflare's FedRAMP FIPS boundary and there uses P-256 plus an early ML-KEM-768 draft (P256Kyber768Draft00), and no FIPS 140 validation of the client was found.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/deployment/mdm-deployment/parameters/) · [Announcement](https://blog.cloudflare.com/post-quantum-warp)
- **VPN client · X25519MLKEM768**. Models: Cloudflare Mesh. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run Mesh nodes on Cloudflare One Client versions at or above the post-quantum minimums with the MASQUE protocol.
  Vendor's wording: X25519MLKEM768 (inherited from Cloudflare One Client)
  Notes: The product table says Mesh 'inherits its post-quantum protection' from the Cloudflare One Client, which is both on-ramp and off-ramp for Mesh traffic. It has no separate status, so the client minimum versions and MASQUE requirement apply.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)
- **TLS · X25519MLKEM768**. Models: Access self-hosted applications (browser, agentless). From Browser with hybrid ML-KEM (Chrome 131+, Edge 131+, Firefox 132+, Safari 26+). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Make sure users run current browsers, and use Cloudflare Tunnel for the application leg.
  Notes: The browser-to-Cloudflare leg of Access uses TLS 1.3 with hybrid key agreement; the origin application does not need to be upgraded for that leg. The leg from Cloudflare to the application follows the Tunnel or origin rules above. Users on browsers without hybrid ML-KEM connect with classical key exchange.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-and-zero-trust/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)
- **TLS · X25519MLKEM768**. Models: Gateway secure web gateway (HTTPS inspection). On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: If you must enable Gateway's FIPS-compliant cipher option, expect classical TLS 1.2 on the inspected leg; otherwise leave it off to get hybrid ML-KEM.
  **Claim check:** Cloudflare's February 23, 2026 launch post is titled "Cloudflare One is the first SASE offering modern post-quantum encryption across the full platform" and says "as long as the origin supports hybrid ML-KEM". Cloudflare's documentation says "Gateway supports post-quantum cryptography using a hybrid key exchange with X25519 and MLKEM768 over TLS 1.3." and "FIPS compliance currently requires TLS version 1.2." Cloudflare does not state whether FIPS mode allows post-quantum key exchange.
  Vendor's wording: X25519MLKEM768; traffic then encrypted with AES-128-GCM
  Notes: The TLS decryption page says Gateway 'supports post-quantum cryptography using a hybrid key exchange with X25519 and MLKEM768 over TLS 1.3'. The egress leg to a third-party site is PQ only if that site supports PQ. The same page says 'FIPS compliance currently requires TLS version 1.2' for its FIPS 140-3 option; since PQ key agreement needs TLS 1.3, FIPS-mode inspection cannot use it. This is an inference from the two statements, not a Cloudflare statement.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/traffic-policies/http-policies/tls-decryption/) · [Announcement](https://blog.cloudflare.com/post-quantum-sase) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-and-zero-trust/)
- **SSH · X25519MLKEM768, mlkem768x25519-sha256**. Models: Access for Infrastructure SSH proxy. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use a client and target SSH server that both offer mlkem768x25519-sha256, and check the negotiated algorithm with ssh -v.
  Vendor's wording: mlkem768x25519-sha256 (hybrid X25519 + ML-KEM-768); host keys and short-lived certificates not PQ
  Notes: The Access for Infrastructure page says the SSH proxy 'defaults to post-quantum encryption across both ingress and egress SSH connections'. The product table lists host keys and short-lived SSH certificates as 'Not yet', so authentication is classical. The target server's SSH daemon must itself offer the hybrid for the egress leg to be PQ. The SSH client must support mlkem768x25519-sha256. Cloudflare states no client version.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/use-cases/ssh/ssh-infrastructure-access/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)

### Cloudflare IPsec / Cloudflare WAN (Magic WAN)

- **IPsec / IKEv2 · ML-KEM-768, ML-KEM-1024**. Models: Cloudflare IPsec tunnels with third-party devices (IKEv2). From IOS XR 26.1.1 (Cisco 8000 Secure Routers); FortiOS 7.6.6. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: firmware update.
  What to do: On a validated router, upgrade to the listed release, add the ML-KEM-768 additional key exchange to the IKE proposal with DH Group 20, enable IKEv2 fragmentation, and verify the negotiated groups.
  Vendor's wording: ML-KEM-768 or ML-KEM-1024 as an additional key exchange alongside DH Group 20 (RFC 9370, draft-ietf-ipsecme-ikev2-mlkem)
  Notes: GA on April 30, 2026 after a closed beta in February 2026; no extra licensing. Requires IKEv2, pre-shared key authentication, IKE\_INTERMEDIATE and IKE\_FOLLOWUP\_KE support and IKEv2 fragmentation; Cloudflare acts only as responder. Cloudflare recommends ML-KEM-768 plus DH Group 20. Authentication stays classical (signatures 'Not yet'). The standard is still an IETF draft. The docs give no on/off default; ML-KEM is used only when the device proposes the ML-KEM transform, so it is opt-in. FIPS not mentioned.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-wan/reference/gre-ipsec-tunnels/) · [Announcement](https://blog.cloudflare.com/post-quantum-ipsec)
- **IPsec / IKEv2 · hybrid-ML-KEM**. Models: Cloudflare One Appliance (formerly Magic WAN Connector), physical or virtual. From Appliance software 2026.2.0. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Confirm the appliance reports software 2026.2.0 or later in the dashboard; no configuration is required.
  Vendor's wording: TLS 1.3 with hybrid ML-KEM control channel that sets a symmetric secret inserted into IPsec ESP
  Notes: The appliance keys its IPsec ESP data plane through a TLS 1.3 hybrid ML-KEM session to Cloudflare instead of IKEv2. Software 2026.2.0 rolled out automatically during each appliance's maintenance window with no manual action. The ESP data plane uses symmetric encryption. Authentication is classical. Hardware model numbers were not found in the PQC pages.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-and-zero-trust/) · [Announcement](https://developers.cloudflare.com/changelog/post/2026-02-11-appliance-post-quantum-encryption/)

### Cloudflare Email Security

- **TLS · X25519MLKEM768**. Models: Email Security inbound MX and outbound SMTP. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: No setting to change; your own mail gateway must also offer hybrid ML-KEM for the hop to your server to be PQ.
  Notes: The changelog says inbound MX and outbound delivery connections 'now negotiate the X25519MLKEM768 hybrid key agreement when the peer supports it', enabled automatically for all Email Security packages (Advantage, Enterprise, Enterprise + PhishGuard). Peers that do not support it stay on classical key exchange.
  [Source, vendor docs](https://developers.cloudflare.com/changelog/post/2026-08-17-post-quantum-key-exchange-mx/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)

### Cloudflare open source

- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87, Kyber, Dilithium**. Models: CIRCL (Cloudflare Interoperable, Reusable Cryptographic Library, Go). From CIRCL 1.5.0. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Treat CIRCL as an unvalidated Go library: prefer your platform's validated crypto module for regulated workloads and pin CIRCL versions you test.
  Vendor's wording: ML-KEM-512/768/1024, Kyber, ML-DSA-44/65/87, Dilithium, X-Wing
  Notes: The README lists ML-KEM (FIPS 203) and ML-DSA (FIPS 204) packages but makes no FIPS 140 validation claim, says the library is offered as-is, recommends caution before production use, and notes not every package is constant time. Cloudflare's PQC support page lists CIRCL signatures from 1.5.0. Cloudflare's July 2026 post says Go-based Cloudflare services use CIRCL for ML-DSA until Go's native support arrives. The version applies to ML-DSA and comes from Cloudflare's support page.
  [Source, vendor docs](https://github.com/cloudflare/circl) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)

## Planned or in preview

### CDN / proxy (all plans)

- **TLS · ML-DSA-44**. Models: Visitor to Cloudflare edge: PQ signatures / certificates (Merkle Tree Certificates). Announced (September 29, 2026). FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: none announced.
  What to do: Nothing to do yet: visitor-facing certificates stay classical (RSA/ECDSA) until Cloudflare's MTC authority is trusted by browsers, so plan on 2027 or later.
  Vendor's wording: Merkle Tree Certificates (MTC); ML-DSA-44 named as the future signature
  Notes: The product table marks visitor-to-edge signatures 'Planned via Merkle Tree Certificates'. The Chrome MTC experiment used bootstrap certificates signed classically (ECDSA-P256) and was wound down in August 2026. Cloudflare says it is building a certificate authority that will issue MTCs, targeting early 2027 for Chrome's Quantum-resistant Root Store, after an evaluation it has not yet passed. Chrome says it does not plan to add standard X.509 post-quantum certificates to its public root store. Visitor connections therefore still authenticate with classical certificates today.
  [Source, vendor announcement](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/) · [Announcement](https://blog.cloudflare.com/pq-ca-with-mtcs/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)
- **TLS · X25519MLKEM768**. Models: Cloudflare internal network (Workers calls to D1, KV, R2 and similar services). Preview (September 2023). On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: Nothing to configure; ask Cloudflare which internal services still use classical key agreement if your data classification requires full coverage.
  **Claim check:** Cloudflare's overview says 'most internal connections' are upgraded; the product table shows partial coverage and no PQ authentication internally.
  Vendor's wording: X25519MLKEM768 (key agreement); no PQ signatures
  Notes: Cloudflare marks internal key agreement as partial: 'A long tail of services is still in the process of being upgraded.' Internal authentication is not post-quantum yet. Customers cannot configure this leg.
  [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/) · [Announcement](https://blog.cloudflare.com/post-quantumify-cloudflare/)

### Cloudflare IPsec / Cloudflare WAN (Magic WAN)

- **IPsec / IKEv2**. Models: IPsec IKE downgrade protection (IKE\_SA\_INIT\_FULL\_TRANSCRIPT\_AUTH). Preview. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: turn on a setting.
  What to do: Ask the Cloudflare account team to enable downgrade protection and confirm your device supports the extension.
  Vendor's wording: IKE\_SA\_INIT\_FULL\_TRANSCRIPT\_AUTH extension
  Notes: The GRE and IPsec page says 'This feature is in beta. Contact your account team to turn on the ipsec\_downgrade\_protection flag for your account.' Both peers must support the extension, so an attacker can still strip ML-KEM from a tunnel without it.
  [Source, vendor docs](https://developers.cloudflare.com/cloudflare-wan/reference/gre-ipsec-tunnels/)

### Cloudflare product suite

- **Other · ML-DSA**. Models: Cloudflare One / full product suite: PQ authentication roadmap. Announced (April 7, 2026). FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: none announced.
  What to do: Treat Cloudflare as key-agreement-ready, not authentication-ready: record PQ authentication as a 2029 target in your plan.
  **Claim check:** Cloudflare's roadmap says 'Cloudflare One offers end-to-end protection when tunnelling traffic through our post-quantum encrypted infrastructure'. The same roadmap dates post-quantum authentication to 2029.
  Vendor's wording: ML-DSA, Merkle Tree Certificates (authentication, planned)
  Notes: Cloudflare's April 7, 2026 roadmap says 'We now target 2029 to be fully post-quantum (PQ) secure including, crucially, post-quantum authentication', across the whole product suite, subject to change. As of today PQ authentication exists only on the Cloudflare-to-origin hop (AOP and COTS). Visitor, Tunnel, WARP, SSH and IPsec authentication remain classical.
  [Source, vendor announcement](https://blog.cloudflare.com/post-quantum-roadmap/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/)

## Detection tooling

These find where older cryptography is in use. They do not add PQC protection.

### Cloudflare analytics

- **Crypto inventory**. Models: PQ key exchange visibility (HTTP Traffic Analytics, Log Explorer, Logpush). How to get it: turn on a setting.
  What to do: Enable the ClientTLSKeyExchangeGroup and OriginTLSKeyExchangeGroup log fields, then report the share of connections on X25519MLKEM768 per zone as your PQ inventory.
  Vendor's wording: Reports negotiated TLS key exchange group, for example X25519MLKEM768
  Notes: The changelog adds the ClientTLSKeyExchangeGroup field to the http\_requests Logpush dataset and Log Explorer. The September 29, 2026 blog adds a TLS Key Exchange card under Analytics \> HTTP Traffic and an OriginTLSKeyExchangeGroup log field for the origin leg; the origin leg appears only in logs, not the dashboard. Neither page names plan limits. Cloudflare Radar publishes Internet-wide PQ adoption separately.
  [Source, vendor docs](https://developers.cloudflare.com/changelog/post/2026-08-20-pqc-key-exchange-visibility/) · [Announcement](https://blog.cloudflare.com/post-quantum-visibility/) · [KB or guide](https://blog.cloudflare.com/post-quantum-visibility/)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **CDN / proxy (all plans) (Authenticated Origin Pulls at global level with ML-DSA)**: The vendor says ML-DSA certificates can be uploaded only at per-zone and per-hostname AOP levels, so global-level AOP gets no ML-DSA. Cloudflare's July 29, 2026 post says ML-DSA certificates can be uploaded only at the per-zone and per-hostname AOP levels; the global level 'will be prioritized at a later date'. ML-DSA keys in expanded encoding are also rejected on upload. [Source, vendor announcement](https://blog.cloudflare.com/post-quantum-authentication-to-origins/) · [KB or guide](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)
- **Cloudflare One (Zero Trust) (Cloudflare One Client on WireGuard tunnel protocol)**: The vendor says PQC requires the MASQUE tunnel protocol, so devices on WireGuard get no PQC. The MDM reference states post-quantum cryptography requires MASQUE; wireguard is the alternative value of warp\_tunnel\_protocol (masque is the default). Devices pinned to WireGuard therefore get no post-quantum key agreement. Cloudflare publishes no plan to add PQ to WireGuard. Key exchange: not post-quantum ready. [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/deployment/mdm-deployment/parameters/)
- **Cloudflare One (Zero Trust) (Cloudflare One Client older than the minimum versions (before 2025.5.735.1 desktop, iOS 1.10, Android/ChromeOS 2.4))**: Older release: the gear can update in place to a release with PQC. The MDM reference lists these as the minimum versions for enable\_post\_quantum; Cloudflare does not publish a statement about what older clients negotiate, so 'no PQ' is inferred from the minimums. Key exchange: not post-quantum ready. [Source, vendor docs](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/deployment/mdm-deployment/parameters/)
- **Cloudflare IPsec / Cloudflare WAN (Magic WAN) (Third-party IPsec devices not on the validated list (including Palo Alto Networks))**: Inferred from absence: third-party IPsec devices are missing from Cloudflare's validated list, which names only Cisco and Fortinet; the vendor does not say it is unsupported. Cloudflare's April 30, 2026 post says IPsec 'does not yet interoperate with Palo Alto Networks' RFC 9370-based implementation' because that vendor shipped before draft-ietf-ipsecme-ikev2-mlkem. Only Cisco and Fortinet are validated; Cloudflare says it continues to test others and to contact the account team. This is 'not yet', not a stated permanent exclusion. Key exchange: not post-quantum ready. [Source, vendor announcement](https://blog.cloudflare.com/post-quantum-ipsec) · [KB or guide](https://developers.cloudflare.com/cloudflare-wan/reference/gre-ipsec-tunnels/)
- **Cloudflare Magic Transit (Magic Transit (GRE / IPsec on-ramps))**: Cloudflare's PQC product page, the PQC and Zero Trust page and the IPsec reference cover Cloudflare IPsec and the Cloudflare One Appliance but never mention Magic Transit. Magic Transit tunnels may share the IPsec service, but Cloudflare does not say so. [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)
- **Cloudflare Spectrum (Spectrum (TCP/UDP proxy))**: Spectrum does not appear in Cloudflare's PQC product table, and the Spectrum documentation home page does not mention post-quantum. Whether TLS passed through or terminated by Spectrum negotiates ML-KEM is not documented. [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/)
- **Cloudflare One (Zero Trust) (Browser Isolation (Remote Browser Isolation))**: Neither the PQC and Zero Trust page nor the Browser Isolation documentation home page mentions post-quantum, and the product table has no Browser Isolation row. The user-facing browser-to-Cloudflare leg likely falls under the visitor-to-edge row, but Cloudflare does not say so. [Source, vendor docs](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-and-zero-trust/)
