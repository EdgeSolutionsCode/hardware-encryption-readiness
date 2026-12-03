# Abnormal AI

**No public position found.** No PQC feature, plan or detection tooling found in public sources.

Category: Email security.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/abnormal-ai.csv](../data/vendors/abnormal-ai.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Nothing found

We searched public sources and found nothing on PQC for these. That does not mean the vendor has no plan.

- **Platform (all products) (SaaS service endpoints and connectors)**: No PQC or hybrid TLS statement found. Vendor privacy guide states TLS 1.2 with 2048-bit RSA key and HTTPS required; TLS 1.3 not mentioned. Guide is undated. Ask whether public endpoints negotiate X25519MLKEM768 and what fronts them. Key exchange: not post-quantum ready. [Source, vendor docs](https://files.abnormalsecurity.com/production/files/Abnormal-AI-Product-Privacy-Guide.pdf)
- **Platform (all products) (Data stores (databases, backups, snapshots))**: Guide states AES 256 on all data stores. Symmetric only; no statement on key-wrapping or KMS algorithms. Hosting is AWS per same guide. No quantum statement. [Source, vendor docs](https://files.abnormalsecurity.com/production/files/Abnormal-AI-Product-Privacy-Guide.pdf)
- **Platform (all products) (Hosting and subprocessors)**: AWS listed as hosting provider (US or EU Ireland); Azure OpenAI and Amazon Bedrock listed for AI functions. Page gives no crypto detail. Whether AWS-fronted endpoints negotiate hybrid ML-KEM is not stated by Abnormal. [Source, vendor docs](https://abnormal.ai/legal/subprocessors)
- **Inbound Email Security (API-based, Microsoft 365 and Google Workspace)**: Page states 'Deploy in 60 seconds via API. No MX changes.' Mail is not routed through Abnormal MX, so the key exchange that matters is the API and connector traffic to Microsoft and Google. No crypto or quantum statement on page. [Source, vendor docs](https://abnormal.ai/platform/inbound-email-security)
- **Account Takeover Protection (Microsoft 365 and Google Workspace sign-in signals)**: Integration is via API to Microsoft 365 and Google Workspace. No crypto or quantum statement on page. Ask which TLS versions and groups the connectors use. [Source, vendor docs](https://abnormal.ai/platform/account-takeover-protection)
- **Security Posture Management (Microsoft 365 (CIS Benchmarks))**: Page says it checks Microsoft 365 against CIS Benchmarks (Entra, Teams, SharePoint, Exchange, Admin Center). Page does not name Slack, Zoom or Workday. No crypto or quantum statement. [Source, vendor docs](https://abnormal.ai/platform/security-posture-management)
- **Messaging Security (Teams and Slack) (Microsoft Teams, Slack)**: Page states 'API-native integrations with Microsoft 365 and Slack'. Page does not name Zoom or Workday. No crypto or quantum statement. [Source, vendor docs](https://abnormal.ai/platform/messaging-security)
- **Abnormal for Zoom (Zoom (launched 2023 with Slack and Teams))**: May 10, 2023 blog says Abnormal extends detection to 'Slack, Microsoft Teams, and Zoom via API integration'. Zoom not on current messaging page; current status unconfirmed. Workday: no Abnormal page found. No crypto statement. [Source, vendor announcement](https://abnormal.ai/blog/email-like-protection-slack-teams-zoom)
- **AI Security Mailbox (abuse mailbox) (User-reported email triage)**: Page describes triage of employee-reported messages and abuse mailboxes. No crypto or quantum statement. [Source, vendor docs](https://abnormal.ai/platform/ai-security-mailbox)
- **Abnormal API and portal (Client API v1 (api.abnormalplatform.com; EU host eu.rest.abnormalsecurity.com))**: SwaggerHub spec (third-party host, Abnormal-published) shows HTTPS base URLs, bearer token and IP allowlisting. Visible portion states no TLS version or key exchange; last 112,000 characters of the spec page not read. Page fetched via WebFetch. [Source, third party](https://api.swaggerhub.com/apis/abnormal-security/abx/1.4.3)
- **Trust center (public parts) (Public trust center and ISO/SOC statements)**: Public page lists SOC 2, ISO 27001, 27701 and 42001 and 'credential and key Management' as an ISP area. No cryptography inventory, PQC or quantum statement found on public pages. [Source, vendor docs](https://abnormal.ai/trust-center)
- **Trust center (gated) (Security Hub)**: Trust center says controls, policies and audit reports are available under NDA at this URL. Not accessed. May hold crypto policy; ask Abnormal directly. [Source, nda](https://security.abnormal.ai)
- **Platform (all products) (FIPS / CMVP)**: NIST CMVP search for vendor name Abnormal, active status, returned no certificates. Trust center lists FedRAMP Moderate badge only, no cryptographic module detail. No quantum statement found on abnormal.ai site or in web searches for post-quantum, quantum-safe, ML-KEM. [Source, vendor docs](https://abnormal.ai/trust-center)
