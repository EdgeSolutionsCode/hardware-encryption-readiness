# Test your own servers

Vendor documents say what a product can do. This page shows how to check what one of your own servers actually does: which key exchange it agrees to with a client that offers post-quantum choices. The tool is [tools/pqc_probe.py](../tools/pqc_probe.py). It covers TLS and SSH. [IPsec / IKEv2](#ipsec-and-ikev2) is not covered; the section below says how to check it on the device.

## Before you start

- **Test only systems you own or are authorized to test.** The tool makes one TLS handshake or one SSH key exchange per endpoint and nothing else. It refuses ranges, wildcards and address blocks, stops at 25 endpoints a run (`--limit` can only lower that) and waits at least one second between endpoints (`--delay`). It is not a scanner.
- **You need Python 3.8 or later, OpenSSL 3.5 or later for TLS, and OpenSSH 9.9 or later for SSH.** Older programs cannot offer the post-quantum groups, so they would report "no" for every server. The tool checks the versions and stops with a message when they are too old. Run `openssl version` and `ssh -V` to see yours.
- **If your system's programs are older**, use newer builds and point the tool at them with `--openssl` and `--ssh`. A container with current packages also works:

  ```
  docker run --rm -v "$PWD":/repo -w /repo alpine:latest sh -c \
    'apk add --no-cache python3 openssl openssh-client >/dev/null && python3 tools/pqc_probe.py intranet.example.com'
  ```

- **Tell whoever watches the logs.** A TLS probe looks like a visit that sends no request. An SSH probe completes the key exchange and then stops at the host-key check, before any authentication, so no user name is sent and no login is attempted. The server may log a connection that closed without authenticating; OpenSSH servers from 9.8 on may count it toward their per-source penalty for such connections.

## Run it

```
python3 tools/pqc_probe.py intranet.example.com
python3 tools/pqc_probe.py vpn.example.com:8443 ssh://jump.example.com
python3 tools/pqc_probe.py --file servers.txt --csv > results.csv
```

| Endpoint written as | Means |
|---|---|
| `host` | TLS on port 443 |
| `host:port` | TLS, or SSH when the port is 22 |
| `tls://host[:port]` | TLS, default port 443 |
| `ssh://host[:port]` | SSH, default port 22 |

`--file` reads one endpoint per line; `#` starts a comment. `--csv` prints CSV instead of plain text. `--also-pq-only` adds one more TLS handshake, only when the server picked a classical group, to tell "not supported" from "supported but not preferred" (see below). The tool prints its notice and the program versions it used to stderr, so redirected output stays clean.

It prints one line per endpoint:

```
ENDPOINT        PROTOCOL  KEY EXCHANGE            POST-QUANTUM  NOTE
intranet:443    TLS 1.3   X25519MLKEM768          yes           The server chose X25519MLKEM768 when the client also offered classical groups.
vpn:8443        TLS 1.2   X25519                  no            The server negotiated TLS 1.2. Post-quantum key exchange needs TLS 1.3.
jump:22         SSH       sntrup761x25519-sha512  non-standard  The server agreed to sntrup761x25519-sha512, a post-quantum exchange that is not ML-KEM. ...
```

The CSV has the same fields plus `observed_at` (UTC) and `tool_version`.

## What the answers mean

| Post-quantum | Meaning |
|---|---|
| `yes` | The session key came from ML-KEM, alone or in a hybrid with a classical exchange: `X25519MLKEM768`, `SecP256r1MLKEM768` or `SecP384r1MLKEM1024` in TLS, `mlkem768x25519-sha256` in SSH. This passes the key-exchange test in [Reading vendor claims](reading-vendor-claims.md#test-1-where-do-the-session-keys-come-from). |
| `non-standard` | A post-quantum exchange that is not the ML-KEM standard: a draft Kyber group in TLS, or `sntrup761x25519-sha512` in SSH. It is designed to resist quantum attack but does not interoperate with the standard, and this repository does not count it as post-quantum ready. |
| `no` | The server picked a classical exchange: X25519, a NIST curve, or a finite-field group. Whatever cipher follows, a recorded session can be opened later. |
| `error` | No answer: the name did not resolve, the port was closed, the connection did not complete in time, or the handshake ended. The note says which. |

In TLS the client offers the three hybrid groups beside classical ones, and the server picks. A `no` therefore means the server chose a classical group when it could have chosen a post-quantum one. Common reasons:

- **The server's TLS library has no ML-KEM.** OpenSSL before 3.5 and many older appliance releases are in this group. [Vendor pages](../README.md#vendors) list the first release with it.
- **It is a setting that is off.** Many products ship it opt-in. A row's "Opt-in" note on the vendor page says so.
- **The server picked TLS 1.2.** Post-quantum key exchange only exists in TLS 1.3. Enable 1.3 first.
- **Something in front answered.** A load balancer, proxy, CDN, firewall doing TLS inspection or WAF terminates TLS for the server behind it. The probe tests whatever answered the handshake, which may be that device and not the application you meant.
- **Supported but not preferred.** With `--also-pq-only` the tool offers only post-quantum groups in a second handshake. If that succeeds, the server supports a post-quantum group but prefers a classical one when both are offered, so ordinary clients get no protection. Change the server's group preference.

In SSH the client's order decides, and this client lists ML-KEM first. A server that supports `mlkem768x25519-sha256` gets chosen, so `no` means the server offers no post-quantum exchange; for OpenSSH servers, version 9.9 or later has it.

An `error` after a refused or closed handshake can also be a size problem: a hybrid key share adds about 1.2 kB to the first TLS message, and some older servers and middleboxes fail on it. Treat that as a finding for the vendor, not as proof that the server is fine.

## What the probe cannot tell you

- **Only the key exchange on that hop.** It does not show whether the rest of the path (the application behind a proxy, a database link, a backup stream) is post-quantum.
- **Nothing about signatures or certificates.** A server can negotiate ML-KEM and still present an RSA or ECDSA certificate. Authentication is a separate question in [Reading vendor claims](reading-vendor-claims.md).
- **Nothing about where the math runs or what it costs.** See Test 2 in the same guide, and ask the vendor for measured rates with post-quantum key exchange on.
- **One client's view at one moment.** A server can pick differently for other clients, other host names on the same address, or after a setting change.

## How it fits with the rest of this repository

- **[Reading vendor claims](reading-vendor-claims.md), test 1.** That test asks where the session keys come from. The probe answers it for TLS and SSH, with the negotiated group named. It also answers the caution there that an offered group is not a negotiated group: the probe reports what the server agreed to.
- **The inventory matcher.** [tools/match_inventory.py](../tools/match_inventory.py) works from your model, part number and version and says what the product can do (ready, enable, update, replace, unknown). The probe says what your server does today. If the matcher says `ready` and the probe says `no`, look for a setting that is off, an older release than you thought, or a device in front. If the probe says `yes` where the matcher says `unknown` or `replace`, send the result in the [Ask about a product](https://github.com/EdgeSolutionsCode/hardware-encryption-readiness/issues/new?template=ask-about-a-product.yml) form: model, firmware version and the probe line. Leave your host names and addresses out; the issue is public.
- **[Observed on live endpoints](../OBSERVED.md).** The same probe, run once against public endpoints that vendor rows describe, with the provider that answered each one named, and shown beside those rows.
- **Other scanners.** The documentation of the `nmap` scripts `ssl-enum-ciphers` and `ssh2-enum-algos` does not mention post-quantum groups, so do not assume their output shows whether a hybrid group is offered. Tenable's plugin reports services that offer post-quantum ciphers; its page says Tenable makes no attempt to determine whether the service is hardened against a post-quantum attack. See [Reading vendor claims](reading-vendor-claims.md#check-it-yourself-where-you-can).

## IPsec and IKEv2

The probe does not test IPsec. To check a tunnel on the device:

1. Bring the tunnel up, then read the negotiated parameters in the device's IKE security association display or logs. A tunnel that agreed a post-quantum exchange lists an ML-KEM key exchange in addition to the classical Diffie-Hellman group. IKEv2 carries it as an additional key exchange ([RFC 9370](https://www.rfc-editor.org/rfc/rfc9370)).
2. A tunnel that lists only a Diffie-Hellman group, such as group 14, 19, 20, 21 or 31, has a classical key exchange.
3. Preshared keys do not change that. A post-quantum preshared key ([RFC 8784](https://www.rfc-editor.org/rfc/rfc8784)) adds a secret to the key derivation, which is a different mechanism from ML-KEM. This repository records such rows as not post-quantum ready for key exchange.
4. To see it on the wire, capture the tunnel setup and open it in Wireshark. The proposal lists the transforms each side offers and the one chosen. Look for key-exchange transforms beyond the first.
5. If the device's display does not name the exchange, ask the vendor which release adds ML-KEM to IKEv2 and how to see the negotiated result. The product's vendor page lists what the vendor has published.

## Sources

- OpenSSL 3.5 changes, with the hybrid and ML-KEM groups: <https://github.com/openssl/openssl/blob/openssl-3.5/CHANGES.md>
- OpenSSL `s_client`, the program used for TLS: <https://docs.openssl.org/3.5/man1/openssl-s_client/>
- OpenSSH release notes, `mlkem768x25519-sha256` and `sntrup761x25519-sha512`: <https://www.openssh.org/releasenotes.html>
- RFC 10024, hybrid key agreement for TLS 1.3, which defines `X25519MLKEM768` and the other hybrid groups: <https://www.rfc-editor.org/info/rfc10024>
- RFC 9370, multiple key exchanges in IKEv2: <https://www.rfc-editor.org/rfc/rfc9370>
- RFC 8784, preshared keys in IKEv2 for post-quantum security: <https://www.rfc-editor.org/rfc/rfc8784>
