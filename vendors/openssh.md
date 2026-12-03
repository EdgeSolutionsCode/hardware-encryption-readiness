# OpenSSH

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Libraries and clients. Scope: OpenSSH and Portable OpenSSH releases.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/openssh.csv](../data/vendors/openssh.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### OpenSSH ssh/sshd

- **SSH · sntrup761x25519-sha512**. Models: Portable OpenSSH. From 8.5p1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in software. How to get it: software update.
  What to do: Do not rely on 8.5-8.8; upgrade to 10.0 or later, which uses post-quantum key exchange by default. Its key exchange (sntrup761x25519-sha512) is post-quantum but not ML-KEM, and does not interoperate with ML-KEM peers.
  Vendor's wording: sntrup761x25519-sha512@openssh.com (Streamlined NTRU Prime + X25519)
  Notes: Release notes call it experimental and say it is disabled by default in 8.5 (it replaced the earlier sntrup4591761x25519-sha512@tinyssh.org method). Must be added to KexAlgorithms by hand.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html)
- **SSH · sntrup761x25519-sha512**. Models: Portable OpenSSH. From 8.9p1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in software. How to get it: software update.
  What to do: Upgrade to 9.0 or later (10.0 or later preferred) so a post-quantum method is chosen first. Its key exchange (sntrup761x25519-sha512) is post-quantum but not ML-KEM, and does not interoperate with ML-KEM peers.
  Vendor's wording: sntrup761x25519-sha512@openssh.com
  Notes: Added to the default KexAlgorithms list AFTER the ECDH methods and before prime-group DH, so it is only selected if the peer offers no curve25519/ECDH. Effectively not used against normal peers. Release notes: 'The next release of OpenSSH is likely to make this key exchange the default method.'
  [Source, vendor docs](https://www.openssh.org/releasenotes.html)
- **SSH · sntrup761x25519-sha512**. Models: Portable OpenSSH. From 9.0p1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum, but not ML-KEM. Runs in software. How to get it: software update.
  What to do: Run 9.0 or later on both client and server and confirm KexAlgorithms has not been overridden; plan to move to 10.x for ML-KEM. Its key exchange (sntrup761x25519-sha512) is post-quantum but not ML-KEM, and does not interoperate with ML-KEM peers.
  **Claim check:** OpenSSH's pq.html says the algorithms are "considered to be safe against attacks from quantum computers" and does not mention the module-lattice research Anthropic published on November 30, 2026.
  Vendor's wording: sntrup761x25519-sha512@openssh.com (Streamlined NTRU Prime + X25519)
  Notes: First release where a PQ hybrid is the preferred default KEX in both ssh and sshd. pq.html: 'OpenSSH has offered post-quantum key agreement (KexAlgorithms) by default since release 9.0 (April 2022)'. Release notes state it is paired with X25519 'as a backstop'. NTRU Prime is a lattice scheme but not ML-KEM (not module-lattice/FIPS 203); no OpenSSH statement about the module-lattice research Anthropic published on November 30, 2026 was found.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://www.openssh.org/pq.html)
- **SSH · ML-KEM-768, mlkem768x25519-sha256, sntrup761x25519-sha512**. Models: Portable OpenSSH. From 9.9p1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade to 9.9 or later (10.x preferred) on both ends to get ML-KEM; older peers fall back to sntrup761 or classical KEX.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 FIPS 203 + X25519); sntrup761x25519-sha512 gains IANA-assigned name
  Notes: 9.9 notes: 'This algorithm "mlkem768x25519-sha256" is available by default.' It was not yet the preferred scheme: pq.html says it became the default scheme in 10.0. Draft reference in notes: draft-kampanakis-curdle-ssh-pq-ke-03; the method is now specified in RFC 10042 (Informational, August 2026; opened at https://www.rfc-editor.org/rfc/rfc10042.html).
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://www.openssh.org/pq.html)
- **SSH · ML-KEM-768, mlkem768x25519-sha256**. Models: Portable OpenSSH. From 10.0p2. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Run OpenSSH 10.0p2 or later on clients and servers; confirm with 'ssh -vv' that mlkem768x25519-sha256 is the negotiated kex.
  Vendor's wording: mlkem768x25519-sha256 (ML-KEM-768 + X25519)
  Notes: First release where ML-KEM hybrid is the preferred default (first entry of default KexAlgorithms, ahead of sntrup761x25519-sha512 and curve25519-sha256 per the ssh\_config man page). Release notes: 'considerably faster than the previous default.' Fixed ML-KEM768x25519 on big-endian systems in the same release. Both sides must run 9.9+ to negotiate it. 10.0p2 is the portable build; use 10.0 or later.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://man.openbsd.org/ssh_config)
- **SSH**. Models: Portable OpenSSH. From 10.1p1. On by default. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: Treat the warning as an inventory signal: upgrade the named server to 9.9 or later or whatever SSH implementation lacks PQ KEX.
  Vendor's wording: WarnWeakCrypto ssh\_config option; warning on non-PQ key exchange
  Notes: ssh client prints 'WARNING: connection is not using a post-quantum key exchange algorithm' when the negotiated KEX is not PQ. On by default; disable per host with 'WarnWeakCrypto no-pq-kex' or globally with 'no'. A detection aid, not a protection.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://www.openssh.org/pq.html)
- **SSH**. Models: Portable OpenSSH. From 10.6 (sshd side); 10.1p1 (ssh side). On by default. FIPS behavior not stated. Hybrid not stated. Runs in software. How to get it: software update.
  What to do: After upgrading servers to 10.6 or later, review sshd logs for the non-PQ warning to list clients that need upgrading.
  Vendor's wording: WarnWeakCrypto sshd\_config option; server logs clients that negotiate non-PQ key agreement
  Notes: 10.6 notes: 'Add the WarnWeakCrypto option to sshd\_config(5). This option was previously available for the client only. This option is enabled by default and will log when the client uses a key agreement scheme that is not post-quantum safe.' Lets an admin find non-PQ clients from server logs.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://man.openbsd.org/sshd_config)
- **SSH · ML-DSA-44**. Models: Portable OpenSSH. From 10.4/10.4p1. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Do not deploy 10.4/10.5 experimental ML-DSA keys; move to 10.6 or later if you want to test the hybrid signature.
  Vendor's wording: mldsa44-ed25519 composite signature (ML-DSA-44 + Ed25519), draft-miller-sshm-mldsa44-ed25519-composite-sigs
  Notes: Experimental in 10.4; 'not enabled by default'; must be added to HostKeyAlgorithms/PubkeyAcceptedAlgorithms; keys made with 'ssh-keygen -t mldsa44-ed25519'. Release 10.6 states keys from this experimental implementation must be regenerated (name changed).
  [Source, vendor docs](https://www.openssh.org/releasenotes.html)
- **SSH · ML-DSA-44**. Models: Portable OpenSSH. From 10.6/10.6p1. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Treat as available for testing after 10.6; classical Ed25519 remains in the hybrid, so keys are not harmed by an ML-DSA break but gain no PQ protection against a quantum attacker if the lattice part falls.
  **Claim check:** OpenSSH's pq.html page (https://www.openssh.org/pq.html) says OpenSSH "will add" post-quantum signatures later; the OpenSSH release notes list a post-quantum signature in 10.6.
  Vendor's wording: ssh-mldsa44-ed25519 (and -cert) hybrid ML-DSA-44 + Ed25519 signature
  Notes: 10.6 notes: 'enable hybrid post-quantum ssh-mldsa44-ed25519 signature algorithm'; no longer uses the @openssh.com suffix, so earlier experimental keys must be regenerated. ssh\_config/sshd\_config man pages (OpenBSD tree) list it at the end of the default HostKeyAlgorithms and PubkeyAcceptedAlgorithms and list /etc/ssh/ssh\_host\_mldsa44\_ed25519\_key among default HostKey files. Whether Portable defaults match the OpenBSD man pages exactly was not separately checked. Signature (authentication) only, no effect on session keys. 10.6p2 also allows it as a CA signature algorithm. ML-DSA is lattice-based; no OpenSSH statement about the module-lattice research Anthropic published on November 30, 2026 was found.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://man.openbsd.org/sshd_config)
- **SSH · ML-DSA-44**. Models: Portable OpenSSH. From 10.6p2. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Runs in software. How to get it: software update.
  What to do: Run 10.6p2 or later; it is the current release as of December 3, 2026.
  Vendor's wording: ssh-mldsa44-ed25519 allowed as CA signature algorithm
  Notes: 10.6p2 notes: 'enable the post-quantum hybrid signature scheme ssh-mldsa44-ed25519 as an allowed CA signature algorithm' (sshd/ssh). Current release at check date is 10.6p2 (2026-11-05); the same release lists unrelated security fixes (a password-authentication bypass on Linux builds without PAM).
  [Source, vendor docs](https://www.openssh.org/releasenotes.html)
- **SSH · mlkem768x25519-sha256, sntrup761x25519-sha512**. Models: Current release 10.6p2 defaults. From 10.6p2. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Keep KexAlgorithms at defaults (or put the mlkem/sntrup methods first) and set a server-side policy to drop classical-only KEX once all clients are upgraded.
  Vendor's wording: Default KexAlgorithms: mlkem768x25519-sha256, sntrup761x25519-sha512, sntrup761x25519-sha512@openssh.com, curve25519-sha256, ecdh-sha2-nistp256/384/521, DH group-exchange/group14/16/18
  Notes: Both PQ KEX methods are hybrids with X25519 and are enabled and preferred; classical methods remain in the default list, so a peer without PQ falls back silently (client shows the 10.1+ warning). Default list taken from the man.openbsd.org page for ssh\_config (OpenBSD tree) and the same list in sshd\_config. No OpenSSH support was found for mlkem768nistp256-sha256 or mlkem1024nistp384-sha384 (defined in RFC 10042); release notes do not mention them.
  [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://man.openbsd.org/ssh_config)
- **SSH · mlkem768x25519-sha256, sntrup761x25519-sha512**. Models: OpenSSL/LibreSSL-linked builds and FIPS-mode distribution builds. From 9.0p1 (sntrup); 9.9p1 (ML-KEM). Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: In FIPS environments, ask the OS vendor whether its OpenSSH build and crypto policy permit mlkem768x25519-sha256; do not assume it is allowed.
  Vendor's wording: mlkem768x25519-sha256; sntrup761x25519-sha512
  Notes: Upstream OpenSSH has no FIPS mode and no FIPS statement in README/INSTALL (INSTALL read; no match). INSTALL requires OpenSSL 1.1.1+ or LibreSSL 3.1.0+ (BoringSSL and AWS-LC also supported; 10.0 added AWS-LC); the PQ KEX code is not tied to a libcrypto version: kexmlkem768x25519.c includes no OpenSSL headers and calls in-tree crypto\_kem\_mlkem768\_\* functions (implementation behind crypto\_api.h was not read). Builds with --without-openssl keep only a subset of algorithms; whether PQ KEX is in that subset is not stated. Distribution FIPS builds (RHEL, Ubuntu Pro FIPS, etc.) are separate vendors' products and need their own check; FIPS-mode crypto-policy may exclude sntrup/X25519.
  [Source, vendor docs](https://raw.githubusercontent.com/openssh/openssh-portable/master/INSTALL) · [Announcement](https://www.openssh.org/releasenotes.html)

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **OpenSSH ssh/sshd (OpenSSH 7.x to 8.8 (before 8.9/9.0))**: Older release: the gear can update in place to a release with PQC. Releases before 9.0 never negotiate PQ KEX by default (8.5-8.8: sntrup experimental, disabled; 8.9: listed behind ECDH). pq.html: 'OpenSSH versions 9.0 and greater support sntrup761x25519-sha512 and versions 9.9 and greater support mlkem768x25519-sha256.' The project publishes no end-of-life policy: the security page, home page and release notes contain no support statement; the project ships fixes mainly in the newest release (security advisories name fixed versions, rarely backports). Distribution packages of old versions may carry backports; ask the OS vendor. Key exchange: not post-quantum ready. [Source, vendor docs](https://www.openssh.org/pq.html)
- **OpenSSH ssh/sshd (OpenSSH 9.0 to 9.8 (ML-KEM absent))**: Older release: the gear can update in place to a release with PQC. PQ KEX present (sntrup761 hybrid, default) but no ML-KEM; ML-KEM arrived in 9.9. If a swap away from lattice KEX or to a NIST-standard KEM is required, these versions cannot do ML-KEM. Row availability reflects ML-KEM only. [Source, vendor docs](https://www.openssh.org/pq.html)
- **OpenSSH ssh/sshd (XMSS hash-based host/user keys (experimental))**: The vendor says experimental XMSS key support was removed in OpenSSH 10.1, so XMSS hash-based keys are not available. 10.1 notes: 'remove experimental support for XMSS keys. This was never enabled by default. We expect to implement a new post-quantum signature scheme in the near future.' That scheme became the ML-DSA-44 + Ed25519 composite in 10.4/10.6. OpenSSH therefore has no non-lattice PQ option (no hash-based signature, no code-based KEM); all shipped PQ key exchange and signature methods are lattice-based. [Source, vendor docs](https://www.openssh.org/releasenotes.html) · [KB or guide](https://www.openssh.org/pq.html)
