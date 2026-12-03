# Observed on live endpoints

Vendors describe their products in documents. This page records what a probe saw when it connected to public endpoints that rows in this repository describe. Each endpoint got one TLS handshake or one SSH key exchange, the same as a browser or an SSH client visiting it. The client was OpenSSL 3.5 or later, or OpenSSH 9.9 or later, so it offered the post-quantum key exchanges and the server's choice shows.

Who answers matters. A site behind a CDN or a web application firewall is answered by that provider's server, not the vendor's, so each observation names who answered and the DNS or banner fact that shows it. Only an answer from the vendor's own servers is compared with the vendor's claim; an answer from another provider's edge is recorded as that provider's.

What an observation shows: the key exchange that one endpoint negotiated with that client at that time. What it does not show: other host names, plans or settings of the same vendor, how the vendor's products behave inside your network, or anything about signatures and certificates. A difference from a row is a question for that row, not a verdict: check the vendor's documentation and the endpoint's settings. Observations are dated; a vendor can change an endpoint at any time.

You can check your own servers the same way: [Test your own servers](docs/test-your-own.md). The probe is [tools/pqc_probe.py](tools/pqc_probe.py). The record is [data/observed.csv](data/observed.csv), and [data/observed-endpoints.csv](data/observed-endpoints.csv) says which vendor row each endpoint tests and how the answering provider was identified. Each vendor page shows its observations beside the claim they test.

17 endpoints from 10 vendors. Answered by the vendor's own servers: 15 (13 post-quantum, 2 classical; 1 differs from the row it tests). Answered by another provider's edge: 2.

## Where an observation differs from the data

- [GitLab](vendors/gitlab.md): **gitlab.com:22** negotiated mlkem768x25519-sha256 (post-quantum: yes) on December 3, 2026, 7:46 PM UTC, answered by GitLab. Row: GitLab.com SaaS, GitLab.com Git over SSH. The row records no post-quantum key exchange in the vendor's documents, but the endpoint negotiated mlkem768x25519-sha256.

## Answered by another provider's edge

- [DigiCert](vendors/digicert.md): **one.digicert.com:443** was answered by Imperva (CNAME sjmqo3x.impervadns.net, an Imperva Cloud WAF name), which negotiated X25519MLKEM768 (post-quantum: yes) on December 3, 2026, 9:56 PM UTC. That is Imperva's key exchange for this host, not DigiCert's own.
- [GitLab](vendors/gitlab.md): **gitlab.com:443** was answered by Cloudflare (A records in Cloudflare's published IPv4 ranges (cloudflare.com/ips-v4); no CNAME), which negotiated X25519MLKEM768 (post-quantum: yes) on December 3, 2026, 7:46 PM UTC. That is Cloudflare's key exchange for this host, not GitLab's own.

## Every observation

| Vendor | Endpoint | Protocol | Negotiated key exchange | Post-quantum | Answered by | Observed | Against the data | Probe |
|---|---|---|---|---|---|---|---|---|
| [Akamai](vendors/akamai.md) | www.akamai.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Akamai | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [AWS](vendors/aws.md) | acm.us-east-1.amazonaws.com:443 | TLS 1.3 | X25519MLKEM768 | yes | AWS | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [AWS](vendors/aws.md) | dynamodb.us-east-1.amazonaws.com:443 | TLS 1.3 | X25519MLKEM768 | yes | AWS | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [AWS](vendors/aws.md) | kms.us-east-1.amazonaws.com:443 | TLS 1.3 | X25519MLKEM768 | yes | AWS | December 3, 2026, 7:45 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [AWS](vendors/aws.md) | s3.us-east-1.amazonaws.com:443 | TLS 1.3 | X25519MLKEM768 | yes | AWS | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [AWS](vendors/aws.md) | secretsmanager.us-east-1.amazonaws.com:443 | TLS 1.3 | X25519MLKEM768 | yes | AWS | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Cloudflare](vendors/cloudflare.md) | www.cloudflare.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Cloudflare | December 3, 2026, 7:45 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [DigiCert](vendors/digicert.md) | one.digicert.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Imperva | December 3, 2026, 9:56 PM UTC | Another provider's answer | pqc\_probe 1.1 (OpenSSL 3.5.10) |
| [GitHub](vendors/github.md) | github.com:22 | SSH | mlkem768x25519-sha256 | yes | GitHub | December 3, 2026, 7:56 PM UTC | Matches | pqc\_probe 1.0 (OpenSSH 10.3p1) |
| [GitHub](vendors/github.md) | github.com:443 | TLS 1.3 | X25519 | no | GitHub | December 3, 2026, 7:56 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [GitLab](vendors/gitlab.md) | gitlab.com:22 | SSH | mlkem768x25519-sha256 | yes | GitLab | December 3, 2026, 7:46 PM UTC | Differs | pqc\_probe 1.0 (OpenSSH 10.3p1) |
| [GitLab](vendors/gitlab.md) | gitlab.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Cloudflare | December 3, 2026, 7:46 PM UTC | Another provider's answer | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Google Cloud](vendors/google-cloud.md) | storage.googleapis.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Google Cloud | December 3, 2026, 7:45 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Google Cloud](vendors/google-cloud.md) | www.google.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Google Cloud | December 3, 2026, 7:45 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Imperva](vendors/imperva.md) | www.imperva.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Imperva | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Microsoft](vendors/microsoft.md) | support.microsoft.com:443 | TLS 1.3 | X25519MLKEM768 | yes | Microsoft | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
| [Okta](vendors/okta.md) | okta.okta.com:443 | TLS 1.2 | ECDH prime256v1 | no | Okta | December 3, 2026, 7:46 PM UTC | Matches | pqc\_probe 1.0 (OpenSSL 3.5.10) |
