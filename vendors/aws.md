# AWS

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: Cloud, Key management, Certificates. Scope: AWS services, including KMS, Certificate Manager, CloudFront, load balancers and Site-to-Site VPN.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/aws.csv](../data/vendors/aws.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### AWS Key Management Service (KMS)

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: ML-DSA key specs ML\_DSA\_44, ML\_DSA\_65, ML\_DSA\_87; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Runs in hardware. How to get it: turn on a setting.
  What to do: Create a new KMS key with an ML\_DSA\_\* key spec and sign with ML\_DSA\_SHAKE\_256; keep classical RSA or ECC keys until every verifier can check ML-DSA.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204); signing algorithm ML\_DSA\_SHAKE\_256
  Notes: Signing and verification only. RAW messages up to 4 KB; larger messages need the EXTERNAL\_MU message type (a 64-byte digest computed outside KMS). The June 13, 2025 launch named two Regions with the rest of the commercial Regions to follow; the current guide lists no Region exclusion for ML-DSA. The key spec cannot be changed after creation, so a different parameter set means a new key.
  [Source, vendor docs](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2025/06/aws-kms-post-quantum-ml-dsa-digital-signatures/) · [KB or guide](https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html)
- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: ML-KEM key specs ML\_KEM\_512, ML\_KEM\_768, ML\_KEM\_1024; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in hardware. How to get it: turn on a setting.
  What to do: Create an ML\_KEM\_\* KMS key and use Encapsulate and Decapsulate to establish shared secrets; plan to pair it with a classical exchange if your policy requires a hybrid.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 (FIPS 203); Encapsulate and Decapsulate APIs, key usage ENCAPSULATE\_DECAPSULATE
  Notes: Standalone ML-KEM key encapsulation (not hybrid); keys are created and protected in FIPS 140-3 Security Level 3 validated HSMs. Not available in the China Regions. The guide says KMS is tracking the IETF PQ-HPKE draft and has no direct Encrypt API for ML-KEM keys yet. No AWS announcement page for this feature was found, so the announced date is blank.
  [Source, vendor docs](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html) · [KB or guide](https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html)
- **TLS · X25519MLKEM768**. Models: KMS API endpoints (public, FIPS); n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update the AWS SDK or CLI to a build that offers ML-KEM (see the SDK row), then check CloudTrail tlsDetails.keyExchange for MLKEM on KMS calls.
  **Observed:** kms.us-east-1.amazonaws.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:45 PM UTC, answered by AWS (A records in AWS's published ranges (ip-ranges.amazonaws.com)). Matches the claim.
  Vendor's wording: Hybrid X25519MLKEM768 (ECDH + ML-KEM) key exchange in TLS 1.3
  Notes: The KMS guide says hybrid PQ TLS works in all Regions where KMS is available, on all endpoints including FIPS 140-3 validated endpoints. The April 2025 launch blog said non-FIPS endpoints only, so the FIPS statement is newer. The server side is on automatically and uses PQ only when the client offers it. The server uses s2n-tls. CloudTrail tlsDetails.keyExchange shows the group used. AWS warns that proxies or DPI firewalls can block the larger ClientHello.
  [Source, vendor docs](https://docs.aws.amazon.com/kms/latest/developerguide/pqtls.html) · [Announcement](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/)

### AWS Certificate Manager (ACM) service endpoints

- **TLS · X25519MLKEM768**. Models: Public service endpoints; n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update the SDK or CLI to a build that offers ML-KEM (see the SDK row) and confirm in CloudTrail tlsDetails.keyExchange.
  **Observed:** acm.us-east-1.amazonaws.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:46 PM UTC, answered by AWS (A records in AWS's published ranges (ip-ranges.amazonaws.com)). Matches the claim.
  Vendor's wording: Hybrid ML-KEM (X25519MLKEM768 family) key exchange in TLS 1.3
  Notes: AWS lists this as transparent: the endpoint prefers PQ key exchange when the client offers it, in commercial and US GovCloud Regions, FIPS and non-FIPS endpoints. Covers the public API endpoints only, not the certificates ACM issues (see the ACM certificates row). Customers must update the client.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [Announcement](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

### AWS Secrets Manager service endpoints

- **TLS · X25519MLKEM768**. Models: Public service endpoints; n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update the SDK or CLI to a build that offers ML-KEM (see the SDK row) and confirm in CloudTrail tlsDetails.keyExchange.
  **Observed:** secretsmanager.us-east-1.amazonaws.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:46 PM UTC, answered by AWS (A records in AWS's published ranges (ip-ranges.amazonaws.com)). Matches the claim.
  Vendor's wording: Hybrid ML-KEM (X25519MLKEM768 family) key exchange in TLS 1.3
  Notes: AWS lists this as transparent: the endpoint prefers PQ key exchange when the client offers it, in commercial and US GovCloud Regions, FIPS and non-FIPS endpoints. As of April 2026 the Secrets Manager caching clients, including the Secrets Manager Agent, prefer hybrid PQ key exchange by default. Customers must update the client.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [Announcement](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

### Amazon S3 endpoints

- **TLS · X25519MLKEM768**. Models: Public service endpoints; n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update the SDK or CLI to a build that offers ML-KEM (see the SDK row) and confirm in CloudTrail tlsDetails.keyExchange.
  **Observed:** s3.us-east-1.amazonaws.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:46 PM UTC, answered by AWS (A records in AWS's published ranges (ip-ranges.amazonaws.com)). Matches the claim.
  Vendor's wording: Hybrid ML-KEM (X25519MLKEM768 family) key exchange in TLS 1.3
  Notes: AWS lists this as transparent: the endpoint prefers PQ key exchange when the client offers it, in commercial and US GovCloud Regions, FIPS and non-FIPS endpoints. Covers regional S3, S3 Tables, S3 Express One Zone and S3 Vectors. S3 data-plane logs show TLS version and cipher suite; key exchange logging is listed as coming soon. Customers must update the client.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/s3-post-quantum-tls-key-exchange-endpoints/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

### AWS Payment Cryptography

- **TLS · hybrid-ML-KEM**. Models: Service API endpoints; n/a (cloud service). From n/a. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update the SDK or CLI to a PQ-TLS capable build and check tlsDetails in CloudTrail.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS
  Notes: Announced as generally available in all AWS Regions at no added cost. The announcement does not mention FIPS endpoints. The application must use an SDK or browser that supports PQ TLS. No post-quantum payment HSM key types were found for this service.
  [Source, vendor announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/aws-payments-cryptography-post-quantum-data-transit)

### Amazon DynamoDB

- **TLS · hybrid-ML-KEM**. Models: Public non-FIPS endpoints; n/a (cloud service). From n/a. On by default. Off in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use the non-FIPS endpoint with an ML-KEM capable client if policy allows; otherwise wait for the FIPS endpoint support AWS lists as coming soon.
  **Observed:** dynamodb.us-east-1.amazonaws.com:443 negotiated X25519MLKEM768 over TLS 1.3 on December 3, 2026, 7:46 PM UTC, answered by AWS (A records in AWS's published ranges (ip-ranges.amazonaws.com)). Matches the claim.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS 1.3
  Notes: Launched in commercial and US GovCloud Regions on non-FIPS endpoints only. Customers who must use FIPS endpoints do not get PQ key exchange here yet.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

### Other AWS service control-plane endpoints

- **TLS · hybrid-ML-KEM**. Models: Most services in the AWS readiness table (for example EC2 Auto Scaling, EBS, EFS, ECR, SQS, SNS, CloudFormation); n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update clients to an ML-KEM capable SDK and check the AWS service table for any service you depend on.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS 1.3
  Notes: AWS describes ML-KEM rollout across customer-facing endpoints as under way. Many rows say the CloudTrail key-exchange field is still coming soon, so the cipher suite is logged but the group may not be. Service-by-service status is in the AWS table; individual services are not repeated here.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

### AWS Private Certificate Authority (Private CA)

- **TLS · hybrid-ML-KEM**. Models: Service API endpoints; n/a (cloud service). From n/a. On by default. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Update clients to an ML-KEM capable SDK.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS 1.3
  Notes: Covers the public API endpoints of Private CA. Certificate algorithms are a separate row.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [KB or guide](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: CA and certificate key algorithms ML\_DSA\_44, ML\_DSA\_65, ML\_DSA\_87; n/a (cloud service). From n/a. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Create a Private CA with an ML\_DSA\_\* key algorithm for new internal PKI and test every verifying client; keep classical CAs until clients accept ML-DSA chains.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (FIPS 204) for CA keys, issued certificates, CRLs and OCSP
  Notes: Available in all commercial Regions, the AWS GovCloud (US) Regions and the China Regions. Standalone ML-DSA signatures, not a hybrid or composite certificate. The announcement does not say whether the signing keys sit in FIPS-validated HSMs. AWS says an ML-DSA certificate from Private CA works with any standard-compliant mTLS client or IKEv2/IPsec peer, so peers must support ML-DSA certificates.
  [Source, vendor announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/aws-private-ca-post-quantum-digital-certificates) · [KB or guide](https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/)

### AWS IAM Roles Anywhere

- **Other · ML-DSA**. Models: Trust anchors; n/a (cloud service). From n/a. Opt-in: has to be turned on. FIPS behavior not stated. PQC only, no classical algorithm. Runs in software. How to get it: turn on a setting.
  What to do: Add an ML-DSA CA as a trust anchor for non-AWS workloads and test the credential helper with ML-DSA certificates.
  Vendor's wording: ML-DSA-signed CA certificates as trust anchors
  Notes: Available in all Regions where IAM Roles Anywhere is available. Lets workloads outside AWS authenticate with certificates from an ML-DSA PKI such as Private CA.
  [Source, vendor announcement](https://aws.amazon.com/about-aws/whats-new/2026/03/iam-roles-anywhere-post-quantum-digital-certificates/)

### AWS CloudHSM

- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87**. Models: hsm2m.medium clusters, ML-DSA via CloudHSM CLI; hsm2m.medium. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Runs in hardware. How to get it: software update.
  What to do: On hsm2m.medium clusters use the CloudHSM CLI key generate-asymmetric-pair ml-dsa command; confirm the cluster is in FIPS mode and the CLI is current.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 key generation and signing (hash function shake256; raw or external-mu data)
  Notes: The CLI pages say that starting September 1, 2026, ML-DSA is available in FIPS mode for hsm2m.medium clusters. The pages do not label the feature GA or preview; treated here as available. The CloudHSM CLI minimum version is not stated by AWS.
  [Source, vendor docs](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-key-generate-asymmetric-pair-mldsa.html) · [KB or guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-crypto-sign-mldsa.html)

### Amazon CloudFront

- **TLS · X25519MLKEM768, SecP256r1MLKEM768**. Models: Viewer-to-edge TLS; security policies TLSv1.2\_2025 and TLSv1.3\_2025 plus all earlier policies; n/a (cloud service). From n/a. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: No CloudFront change needed; make sure viewers use a browser or client that offers X25519MLKEM768, and consider TLSv1.3\_2025 to drop TLS 1.2 clients.
  Vendor's wording: Hybrid X25519MLKEM768 and SecP256r1MLKEM768 key exchange (TLS 1.3 only)
  Notes: PQ is on in every existing security policy with no setting to change, at no added charge. The September 2025 announcement also added TLSv1.3\_2025, a TLS 1.3-only policy. The documentation table lists TLSv1.3 under every policy. CloudFront FIPS behavior is not stated in the documentation. Only viewer-to-edge is covered.
  [Source, vendor docs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2025/09/amazon-cloudfront-TLS-policy-post-quantum-support/)

### Elastic Load Balancing

- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: Application Load Balancer (ALB) TLS listeners; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Set each HTTPS listener to ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09 (or the Res-FIPS-PQ variant) and check the access-log key-exchange field; the CLI and CloudFormation default will not do it for you.
  Vendor's wording: Hybrid X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 (TLS 1.3 only). Policies: ELBSecurityPolicy-TLS13-1-3-PQ-2025-09, -1-2-PQ-2025-09, -1-2-Res-PQ-2025-09, -1-2-Ext2-PQ-2025-09, -1-2-Ext1-PQ-2025-09, -1-0-PQ-2025-09; FIPS: ELBSecurityPolicy-TLS13-1-3-FIPS-PQ-2025-09, -1-2-FIPS-PQ-, -1-2-Res-FIPS-PQ-, -1-2-Ext2-FIPS-PQ-, -1-2-Ext1-FIPS-PQ-, -1-2-Ext0-FIPS-PQ-, -1-0-FIPS-PQ-2025-09
  Notes: Available in all commercial Regions, GovCloud (US) and China Regions at no added cost. The console default for new listeners is ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09; the CLI, CloudFormation and CDK default is still ELBSecurityPolicy-2016-08 with no PQ. Every FIPS 2025-09 policy has a FIPS-PQ variant. TLS 1.2 clients on a PQ policy use classical key exchange. AWS recommends the Res-PQ policy (or Res-FIPS-PQ) for the least client breakage.
  [Source, vendor docs](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls/)
- **TLS · ML-KEM-1024**. Models: ALB CNSA 2.0 interop policies; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Use these only where CNSA 2.0 requires ML-KEM-1024 and every client supports it; otherwise use the hybrid Res-PQ policy.
  Vendor's wording: Pure ML-KEM-1024 key exchange, no classical fallback group. Policies: ELBSecurityPolicy-TLS13-1-3-CNSA2-INTEROP1-FIPS-PQ-2026-07, ELBSecurityPolicy-TLS13-1-2-CNSA2-INTEROP2-FIPS-PQ-2026-07, ELBSecurityPolicy-TLS13-1-2-CNSA2-INTEROP3-FIPS-PQ-2026-07
  Notes: The ALB guide says these CNSA 2.0 interop policies use ML-KEM-1024 and do not use hybrid groups such as X25519MLKEM768. ML-KEM-1024 key exchange is available on TLS 1.3 connections only. They are meant for CNSA 2.0 environments. The NLB policy page lists no CNSA 2.0 policy. No announcement date was found; the 2026-07 suffix is the policy version.
  [Source, vendor docs](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html)
- **TLS · X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024**. Models: Network Load Balancer (NLB) TLS listeners; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Set each TLS listener to a PQ policy and check the access-log key-exchange field.
  Vendor's wording: Hybrid X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 (TLS 1.3 only); same ELBSecurityPolicy-TLS13-\*-PQ-2025-09 and \*-FIPS-PQ-2025-09 names as ALB
  Notes: Same default behavior as ALB: console default is ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09, CLI and CloudFormation default is ELBSecurityPolicy-2016-08. Available in all commercial, GovCloud (US) and China Regions per the announcement. NLB access logs include the key exchange.
  [Source, vendor docs](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls/)

### Amazon API Gateway

- **TLS**. Models: REST APIs and custom domains, Regional and private endpoints; n/a (cloud service). From n/a. Opt-in: has to be turned on. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange not stated. Runs in software. How to get it: turn on a setting.
  What to do: Set the security policy on each REST API and custom domain to SecurityPolicy\_TLS13\_1\_2\_PQ\_2025\_09 (or the FIPS\_PFS\_PQ one) with an endpoint access mode, then test clients.
  Vendor's wording: Hybrid PQ key exchange in TLS 1.3. Policies: SecurityPolicy\_TLS13\_1\_2\_PQ\_2025\_09, SecurityPolicy\_TLS13\_1\_2\_PFS\_PQ\_2025\_09, SecurityPolicy\_TLS13\_1\_2\_FIPS\_PFS\_PQ\_2025\_09
  Notes: Defaults today are TLS\_1\_0 for new Regional and edge-optimized APIs and TLS\_1\_2 for private APIs and for custom domains, none of which is PQ. Policies starting SecurityPolicy\_ also need an endpoint access mode (BASIC or STRICT). The page does not say which key exchange groups the PQ policies use. FIPS policies use the AWS-LC FIPS validated module. A policy change takes about 15 minutes to apply. No announcement date was found, so the announced date is blank.
  [Source, vendor docs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies-list.html) · [Announcement](https://aws.amazon.com/blogs/compute/enhancing-api-security-with-amazon-api-gateway-tls-security-policies/) · [KB or guide](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies.html)

### AWS Transfer Family

- **SSH · ML-KEM-768, ML-KEM-1024, mlkem768x25519-sha256**. Models: SFTP servers; TransferSecurityPolicy-2025-03, TransferSecurityPolicy-FIPS-2025-03, TransferSecurityPolicy-AS2Restricted-2025-07; n/a (cloud service). Opt-in: has to be turned on. Works in FIPS mode. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Edit each SFTP server to TransferSecurityPolicy-2025-03 (or FIPS-2025-03) and have partners use an SSH client that offers an mlkem hybrid KEX.
  Vendor's wording: mlkem768x25519-sha256, mlkem768nistp256-sha256, mlkem1024nistp384-sha384 (hybrid ML-KEM with X25519, P-256 or P-384)
  Notes: The guide names TransferSecurityPolicy-2025-03 and TransferSecurityPolicy-FIPS-2025-03; the policy table also shows the AS2Restricted-2025-07 policy carrying the mlkem key exchanges (AS2 does not use SSH key exchange). The guide says the FIPS policy's PQ methods are FIPS approved under NIST SP 800-56Cr2 using AWS-LC. Defaults are TransferSecurityPolicy-2024-01 (console, API, CLI) and TransferSecurityPolicy-2018-11 (CloudFormation), neither PQ. FIPS endpoints and FIPS policies exist only in some Regions. AWS says the key exchange names follow an IETF draft and may change. The client must offer ML-KEM hybrid key exchange. The guide's example uses OpenSSH 9.9.
  [Source, vendor docs](https://docs.aws.amazon.com/transfer/latest/userguide/post-quantum-security-policies.html) · [Announcement](https://aws.amazon.com/blogs/security/post-quantum-hybrid-sftp-file-transfers-using-aws-transfer-family/) · [KB or guide](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html)

### AWS Site-to-Site VPN

- **IPsec / IKEv2 · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: IKEv2 tunnels, additional key exchange rounds (RFC 9370); n/a (cloud service). From Customer gateway must support RFC 9370 and the chosen ML-KEM method. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: turn on a setting.
  What to do: Pick an ML-KEM method your customer gateway supports (for example 36), add it as a required or optional round in phase 1 and phase 2 on each tunnel, and test the customer gateway first.
  Vendor's wording: ML-KEM-512 (method 35), ML-KEM-768 (36), ML-KEM-1024 (37) as additional IKEv2 key exchange rounds, up to 7 rounds, after the classical Diffie-Hellman exchange
  Notes: Available in all commercial Regions and AWS GovCloud (US) Regions at no extra charge. Set per tunnel through CreateVpnConnection or ModifyVpnTunnelOptions (Phase1AdditionalKeyExchanges and Phase2AdditionalKeyExchanges, each round 'required' or 'optional'). A required round fails the tunnel if the customer gateway does not negotiate it. Existing tunnels do not change. AWS's pages do not say whether virtual private gateway, transit gateway and accelerated tunnels all support it, and do not mention FIPS. AWS lists VPN observability for key exchange as coming soon. A third-party test (Classmethod) saw no phase 2 key exchange in the AWS logs with phase 2 set to required; AWS's pages do not address that.
  [Source, vendor docs](https://docs.aws.amazon.com/vpn/latest/s2svpn/data-protection.html) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/site-to-site-vpn-post-quantum/) · [KB or guide](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VpnAdditionalKeyExchangeRequest.html)

### AWS Direct Connect

- **Management plane · hybrid-ML-KEM**. Models: API endpoints; n/a (cloud service). From n/a. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Use an ML-KEM capable SDK, CLI or browser when you associate a CKN/CAK pair.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS 1.3
  Notes: The readiness table lists Direct Connect API endpoints as hybrid PQ and says customers must use updated clients when configuring MACsec. FIPS and Region details are not stated for this row.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [KB or guide](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)

### Amazon Aurora, Amazon RDS and Amazon DocumentDB

- **TLS**. Models: Aurora MySQL, Aurora PostgreSQL, RDS for MySQL, MariaDB, PostgreSQL, DocumentDB data plane; n/a (cloud service). From Aurora MySQL 8.4.8; RDS MySQL 8.4.11; MariaDB 12.3.3; PostgreSQL 18. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange not stated. Runs in software. How to get it: software update.
  What to do: Upgrade each database to the minimum engine version, enable the PQ groups, and use a PQ-capable client library.
  Vendor's wording: Hybrid PQ key exchange for client-to-database TLS (PostgreSQL via the ssl\_groups parameter)
  Notes: Opt-in: upgrade the engine to at least the listed version, change the SSL groups where the engine needs it, and update clients. The announced date is the RDS for PostgreSQL announcement (September 24, 2026); other engines have their own launch notices. AWS notes that PostgreSQL logs only TLS version and cipher suite today. FIPS behavior is not stated. DocumentDB starts at 8.0.3. PostgreSQL 18 applies to both Aurora PostgreSQL and RDS PostgreSQL.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [Announcement](https://aws.amazon.com/about-aws/whats-new/2026/09/postgresql-post-quantum-tls-key-exchange/)

### AWS-LC (cryptographic library)

- **Other · ML-KEM-512, ML-KEM-768, ML-KEM-1024**. Models: AWS-LC FIPS 3.0, CMVP certificate #5298; n/a (cloud service). From AWS-LC 3 Cryptographic Module (dynamic). Works in FIPS mode. PQC only, no classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Build or deploy products on AWS-LC FIPS 3.0 when you need a FIPS-validated ML-KEM; confirm the certificate and your build match.
  Vendor's wording: ML-KEM-512, ML-KEM-768, ML-KEM-1024 inside the FIPS 140-3 module boundary
  Notes: NIST lists certificate #5298 as FIPS 140-3 Overall Level 1, status Active, validated 6/3/2026 (lab atsec), sunset 6/2/2031, valid in approved mode, with ML-KEM KeyGen and EncapDecap in the approved algorithm list and no ML-DSA entry. The December 10, 2024 blog (module then in process) says this makes AWS-LC the first open-source module with PQ algorithms in the FIPS module; that first claim is AWS's own and was not independently confirmed. AWS documents AWS-LC as the FIPS cryptography behind the API Gateway FIPS policies (that page cites CMVP certificate 4631, an earlier module) and the Transfer Family FIPS policies.
  [Source, vendor announcement](https://aws.amazon.com/blogs/security/aws-lc-fips-3-0-first-cryptographic-library-to-include-ml-kem-in-fips-140-3-validation) · [KB or guide](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5298)
- **Other · ML-DSA-44, ML-DSA-65, ML-DSA-87, SLH-DSA**. Models: ML-DSA and SLH-DSA in AWS-LC; n/a (cloud service). From n/a. Off in FIPS mode. PQC only, no classical algorithm. Runs in software. How to get it: software update.
  What to do: Use AWS-LC ML-DSA for non-FIPS signing; do not describe it as FIPS validated; ask AWS about SLH-DSA.
  Vendor's wording: ML-DSA-44, ML-DSA-65, ML-DSA-87 (library); SLH-DSA listed only as a standard
  Notes: The AWS-LC post-quantum README says the library supports ML-KEM and ML-DSA. The NIST certificate #5298 approved algorithm list has no ML-DSA entry, so ML-DSA is outside the validated module today. The README lists FIPS 205 (SLH-DSA) under standards only and makes no support claim. s2n-tls needs AWS-LC 1.50.0 or later for ML-DSA.
  [Source, vendor docs](https://github.com/aws/aws-lc/blob/main/crypto/fipsmodule/PQREADME.md)

### s2n-tls (open-source TLS library)

- **TLS · ML-KEM-1024, X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, ML-DSA**. Models: default\_pq security policy, numbered 20250721; n/a (cloud service). From Built with AWS-LC (ML-DSA needs AWS-LC 1.50.0 or later). Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Build s2n-tls with AWS-LC and select the default\_pq (or a CNSA 2.0) security policy.
  Vendor's wording: Hybrid x25519+mlkem768, secp256r1+mlkem768, secp384r1+mlkem1024; pure mlkem1024 in CNSA 2.0 policies; ML-DSA authentication
  Notes: PQ is on only when a PQ security policy such as default\_pq is chosen; the numbered form of default\_pq is 20250721 and the name can change with library updates. s2n-tls falls back to a classical group if the peer lacks PQ. Only ML-KEM is supported for key exchange and only ML-DSA for authentication; the older Kyber groups described in earlier s2n-tls docs are gone from this guide.
  [Source, vendor docs](https://github.com/aws/s2n-tls/blob/main/docs/usage-guide/topics/ch16-post-quantum.md)

### AWS SDKs and CLI (client side of hybrid PQ TLS)

- **TLS · X25519MLKEM768**. Models: Go, Node.js, Kotlin, Rust, Java, C++, Python, CLI v2, .NET, PHP, Ruby; n/a (cloud service). From Go 1.24; Node.js 22.20; Kotlin SDK 1.5.78; Java SDK v2 2.35.11. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: software update.
  What to do: Upgrade runtimes and SDKs to at least the listed versions (or OpenSSL 3.5 or later) and verify with the CloudTrail tlsDetails.keyExchange field.
  Vendor's wording: Hybrid X25519MLKEM768 and related ML-KEM groups in TLS 1.3
  Notes: Go, Node.js, Kotlin (Linux), Rust and Java (CRT client) turn PQ TLS on by default at the listed versions. The C++ SDK needs the CRT HTTP client opted in. Python, PHP, Ruby and .NET on Linux depend on system OpenSSL 3.5 or later, and on Linux Python the crypto policy must also allow PQ groups (Amazon Linux 2023 example: update-crypto-policies --set DEFAULT:PQ). On macOS and Windows the SDKs use system TLS libraries. The page says nothing about FIPS endpoint behavior. Node.js 24.9.0 also qualifies. Kotlin SDK 1.5.78 is for Linux. Java SDK v2 2.35.11 needs AwsCrtHttpClient or JDK 27. Other starting points: Rust crates released after 8/29/2025; C++ SDK 1.11.673 (opt-in CRT client); AWS CLI v2 2.34.54 (Linux); .NET 10 on Windows; OpenSSL 3.5 or later for Python, PHP, Ruby and .NET on Linux.
  [Source, vendor docs](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)

## Planned or in preview

### Amazon DynamoDB

- **TLS · hybrid-ML-KEM**. Models: FIPS endpoints and DynamoDB Accelerator (DAX); n/a (cloud service). From n/a. Announced. Default not stated. Waiting on FIPS validation. Hybrid with a classical algorithm. Key exchange: post-quantum ready. Runs in software. How to get it: none announced.
  What to do: Keep DynamoDB FIPS and DAX traffic on the classical-only list in your inventory until AWS ships PQ there.
  Vendor's wording: Hybrid ML-KEM key exchange in TLS
  Notes: AWS says support in DAX and FIPS endpoints is coming soon. No date is given.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

### Amazon CloudFront

- **TLS · hybrid-ML-KEM**. Models: CloudFront-to-origin connections; n/a (cloud service). From n/a. Announced. Default not stated. FIPS behavior not stated. Hybrid with a classical algorithm. Key exchange: not post-quantum ready. Runs in software. How to get it: none announced.
  What to do: Treat the origin leg as classical and ask AWS for a date.
  Vendor's wording: Hybrid ML-KEM (planned); origin docs list classical curves prime256v1, secp384r1, X25519 only
  Notes: AWS says PQ support for CloudFront-to-origin connections is coming soon, with no date. The origin cipher page today lists only classical curves, so the origin leg of a CloudFront request is not post-quantum protected.
  [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) · [KB or guide](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-ciphers-cloudfront-to-origin.html)

## Nothing found

No public PQC statement was found for these vendors. That does not mean the vendor has no plan.

- **AWS Key Management Service (KMS) (Hash-based signature key specs (SLH-DSA, LMS); n/a (cloud service))**: The key spec reference lists no SLH-DSA or LMS spec. KMS signing options post-quantum are lattice-based (ML-DSA) only, so a break in lattice math would leave no non-lattice PQ signing key in KMS. [Source, vendor docs](https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html)
- **AWS Certificate Manager (ACM) certificates (ACM public and private certificates; n/a (cloud service))**: The ACM characteristics page lists only RSA and ECDSA key algorithms, and says Private CA-signed certificates must match the CA's RSA or ECDSA family. No ML-DSA or other PQ certificate type is listed for ACM-issued certificates. Public ACM certificates chain to Amazon Trust Services roots. [Source, vendor docs](https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate.html)
- **AWS CloudHSM (hsm1.medium clusters; hsm1.medium)**: The CloudHSM ML-DSA pages name hsm2m.medium only. No AWS page says hsm1.medium gets ML-DSA, and none says it will not. [Source, vendor docs](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-crypto-sign-mldsa.html)
- **AWS CloudHSM (Client-to-HSM data-plane channel; n/a (cloud service))**: AWS says the data plane is a channel encrypted end-to-end between your client and the HSM inside your VPC, and gives no algorithm detail or PQ statement. The control-plane API endpoints do have hybrid PQ TLS. [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
- **AWS CloudHSM (ML-KEM mechanisms; n/a (cloud service))**: The AWS migration page lists CloudHSM for ML-DSA only; no CloudHSM ML-KEM key or mechanism page was found. [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/)
- **Amazon CloudFront (Viewers using TLS 1.2 or earlier; n/a (cloud service))**: The vendor says quantum-safe key exchange works only on TLS 1.3 connections, so viewers using TLS 1.2 or earlier get no PQC. The documentation says quantum-safe key exchange works only on TLS 1.3 connections; TLS 1.2 and earlier use classical ECDHE or RSA. Legacy policies such as SSLv3, TLSv1 and TLSv1.1\_2016 still let those older clients connect without PQ. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html)
- **Elastic Load Balancing (Gateway Load Balancer (GWLB); n/a (cloud service))**: GWLB forwards IP packets over GENEVE and the page describes no TLS listener, certificate or security policy, so there is no PQ setting. Whether traffic through it is PQ protected depends on the traffic itself and on the third-party appliance. [Source, vendor docs](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html)
- **Elastic Load Balancing (Classic Load Balancer (CLB); n/a (cloud service))**: The vendor says the Classic Load Balancer has no PQC plan and tells customers to migrate to an Application or Network Load Balancer. AWS's PQ readiness table says No PQC plan for the Classic Load Balancer and tells customers to migrate to Elastic Load Balancing. Key exchange: not post-quantum ready. [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
- **Elastic Load Balancing (Policies without PQ in the name: ELBSecurityPolicy-2016-08, ELBSecurityPolicy-TLS13-1-2-FIPS-2023-04 and other pre-2025 policies, and the RFC 9151 policies; n/a (cloud service))**: The vendor says only policies with PQ in the name offer hybrid PQ key exchange, so the listed older policies get no PQC. Only policies with PQ in the name offer hybrid PQ key exchange. The ALB guide says RFC 9151 policies do not support hybrid PQ groups. ELBSecurityPolicy-2016-08 is the default when a listener is created from the CLI, CloudFormation or CDK. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html)
- **Amazon API Gateway (HTTP APIs, WebSocket APIs, and edge-optimized REST APIs and domains; n/a (cloud service))**: HTTP and WebSocket APIs can only use TLS\_1\_2. The edge-optimized policy table (SecurityPolicy\_TLS13\_2025\_EDGE and others) has no PQ policy. API Gateway only supports TLS 1.2 on egress, so calls from API Gateway to a backend cannot negotiate TLS 1.3 PQ. No statement on plans was found. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies.html) · [KB or guide](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies-list.html)
- **AWS Transfer Family (Policies without ML-KEM: TransferSecurityPolicy-2024-01, -2023-05, -2022-03, -2020-06, -2018-11, -SshAuditCompliant-2025-02, and the FIPS-2024-01, -2024-05, -2023-05, -2020-06 policies; n/a (cloud service))**: Inferred from absence: no ML-KEM key exchange appears in the policy table for these Transfer security policies; the vendor does not say it is unsupported. The policy table shows no mlkem key exchange in these policies, including the current default TransferSecurityPolicy-2024-01 and every earlier FIPS policy. FIPS users need TransferSecurityPolicy-FIPS-2025-03 to get PQ. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html)
- **AWS Transfer Family (TransferSecurityPolicy-PQ-SSH-Experimental-2023-04 and TransferSecurityPolicy-PQ-SSH-FIPS-Experimental-2023-04; n/a (cloud service))**: Older release: the gear can update in place to a release with PQC. AWS marks the experimental Kyber-based policies deprecated and recommends the new policies. The SFTP blog says AWS moved from Kyber to ML-KEM. [Source, vendor docs](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html)
- **AWS Transfer Family (FTPS, FTP and AS2 servers; n/a (cloud service))**: PQ is documented for SFTP only. FTPS policies list classical TlsCiphers and no PQ key exchange group; plain FTP is unencrypted. The AWS readiness table also lists only SFTP for Transfer Family. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html)
- **AWS Site-to-Site VPN (IKEv1 tunnels and customer gateways without RFC 9370 support; n/a (cloud service))**: This is inferred from absence: IKEv1 tunnels are missing from the IKEv2-only PQ documentation; the vendor does not say it is unsupported. AWS documents PQ only for IKEv2 tunnels and says the tunnel must be upgraded to IKEv2 first. A required ML-KEM round will not establish against a customer gateway that lacks RFC 9370 support. AWS names no IKEv1 plan; this is an inference from the documented scope, not an explicit end-of-support statement. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/vpn/latest/s2svpn/data-protection.html) · [KB or guide](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
- **AWS Direct Connect (MACsec on dedicated 10, 100 and 400 Gbps connections; n/a (cloud service))**: MACsec keys come from a customer-supplied static CKN/CAK pair and only 256-bit keys are supported; no PQ MACsec option is documented. The guide recommends TLS 1.3 with ML-KEM only for the channel that delivers the CKN/CAK pair to AWS (associate-mac-sec-key), not for the MACsec link itself. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)
- **AWS SDKs and CLI (client side of hybrid PQ TLS) (AWS SDK for SAP, AWS SDK for Swift, AWS Tools for Windows PowerShell; n/a (cloud service))**: The vendor says AWS SDK for SAP, AWS SDK for Swift and AWS Tools for Windows PowerShell have no plans to support PQ TLS. AWS lists these three as having no plans to support PQ TLS. Callers using them will use classical key exchange to AWS endpoints. Key exchange: not post-quantum ready. [Source, vendor docs](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)
- **AWS Nitro System and AWS-managed firmware signing (Nitro hypervisor, Nitro cards and attestation signing; n/a (cloud service))**: No AWS page found says whether Nitro firmware signing or the Nitro attestation chain uses ML-DSA or any PQ signature. The AWS migration page says long-lived devices with fixed roots of trust should adopt quantum-resistant roots of trust now and points customers to Private CA ML-DSA for their own devices. [Source, vendor docs](https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/)
