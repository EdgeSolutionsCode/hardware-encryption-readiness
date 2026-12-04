#!/usr/bin/env python3
"""Validate the vendor files and rebuild the files generated from them.

Standard library only; Python 3.8 or later.

    python3 tools/build.py validate          check data/registry.csv and every vendor file
    python3 tools/build.py fmt               rewrite vendor files in canonical CSV form
    python3 tools/build.py build             validate, then rewrite every generated file,
                                             including the vendor pages in vendors/
    python3 tools/build.py check             validate, then fail if a generated file is stale
    python3 tools/build.py gaps SLUG         print one vendor's open questions
    python3 tools/build.py import FILE...    convert import CSVs into vendor files

Contributors edit data/vendors/<slug>.csv, data/catalog/<slug>.csv and
data/releases/<slug>.csv and run validate. Maintainers run build after merging. Field rules: docs/SCHEMA.md. Collection steps: docs/COLLECTING.md.
"""

import argparse
import csv
import datetime
import hashlib
import io
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "vendors"
REGISTRY = ROOT / "data" / "registry.csv"
README = ROOT / "README.md"
VENDORS_CSV = ROOT / "vendors.csv"
PRODUCTS_CSV = ROOT / "products.csv"
GAPS_MD = ROOT / "GAPS.md"
PAGES_DIR = ROOT / "vendors"
SCHEMA_MD = ROOT / "docs" / "SCHEMA.md"

# Columns of a vendor file. The first 27 are the import format; the last two
# are filled in the repo (pqc_algorithms by import or by hand). Import matches
# import files by header name, so their column order does not matter.
COLUMNS = [
    "vendor", "product_line", "model_or_series", "part_number", "hardware_generation",
    "min_version", "feature_area", "algorithms", "default_state", "fips_interaction",
    "availability", "announced_date", "source_url", "source_access", "checked_date",
    "notes", "algorithm_family", "hybrid", "crypto_agility", "customer_action",
    "source_type", "announcement_url", "kb_url", "upgrade_path",
    "pqc_key_exchange", "implementation", "claim_check",
    "pqc_algorithms", "partner_confirmed",
]
IMPORT_COLUMNS = COLUMNS[:27]
BASE_COLUMNS = COLUMNS[:16]
URL_COLUMNS = ("source_url", "announcement_url", "kb_url")
REGISTRY_COLUMNS = ["slug", "vendor", "category", "domains", "scope"]


def vocab(*rows):
    return OrderedDict((value, {"label": label, "meaning": meaning}) for value, label, meaning in rows)


FEATURE_AREA = vocab(
    ("ipsec-ikev2", "IPsec / IKEv2", "Site-to-site VPN: IKEv2 key exchange and authentication."),
    ("tls", "TLS", "TLS for services the product offers or proxies: web, API, load balancing, inspection, decryption."),
    ("ssh", "SSH", "SSH key exchange, host keys or user authentication."),
    ("macsec", "MACsec", "MACsec key agreement on network links."),
    ("vpn-client", "VPN client", "Remote-access VPN: the client and the gateway it connects to."),
    ("management-plane", "Management plane", "The product's own admin access: web UI, API and CLI sessions."),
    ("firmware-signing", "Firmware signing", "Signatures on firmware, OS images or update packages."),
    ("secure-boot", "Secure boot", "Signature checks in the boot chain."),
    ("root-of-trust", "Root of trust", "The hardware or silicon root of trust that anchors those checks."),
    ("data-at-rest", "Data at rest", "Stored-data encryption and the key exchange or key wrapping around it. AES-256 alone is not PQC."),
    ("backup-transport", "Backup transport", "Backup data moving between backup components."),
    ("crypto-inventory", "Crypto inventory", "Tooling that finds where classical cryptography is in use. Adds no PQC protection and does not count toward Shipping in part."),
    ("other", "Other", "A PQC feature outside these areas, such as cryptographic libraries or Fibre Channel encryption. Say what it is in notes."),
)
DEFAULT_STATE = vocab(
    ("on", "On by default", "Works after install or upgrade with no configuration."),
    ("opt-in", "Opt-in", "Has to be enabled or configured."),
    ("n/a", "Not applicable", "Nothing to switch on, or no PQC feature on this row."),
    ("unknown", "Unknown", "The sources do not say."),
)
FIPS_INTERACTION = vocab(
    ("compatible", "Works in FIPS mode", "The vendor says the feature works with FIPS mode on."),
    ("not-in-fips-mode", "Off in FIPS mode", "FIPS mode turns the feature off or blocks it."),
    ("pending-validation", "Waiting on FIPS validation", "The PQC code is outside the validated module, or the vendor holds it back until a validated version exists."),
    ("n/a", "Not applicable", "No PQC feature on the row: nothing found, not supported, detection tooling, or only a mechanism such as preshared keys."),
    ("unknown", "Unknown", "The sources do not say."),
)
AVAILABILITY = vocab(
    ("ga", "Generally available", "In a released, supported version."),
    ("preview", "Preview", "In a beta, preview, early-access or tech-preview release."),
    ("announced", "Announced", "A public statement of plans only. Put the date or target release in announced_date."),
    ("not-supported", "Not supported", "Gear or a platform that cannot run the release that carries PQC, per the vendor's own statement or its end-of-life or end-of-sale notice. Name the models and cite the source. An older version that can update in place is none-found, and so is anything inferred from absence."),
    ("none-found", "None found", "No public statement was found. This does not mean the vendor has no plan."),
)
NO_FEATURE = ("none-found", "not-supported")
SOURCE_ACCESS = vocab(
    ("public", "Public", "Anyone can read it without signing in."),
    ("free-login", "Free account login", "Needs a free account anyone can create."),
    ("partner-portal", "Partner portal", "Needs a reseller or partner login."),
    ("customer-portal", "Customer support portal", "Needs a customer or support-contract login."),
    ("nda", "NDA", "The vendor shares it only under a non-disclosure agreement."),
    ("sales-contact", "Sales contact only", "The vendor says to ask sales or the account team."),
    ("none-found", "None found", "No source found; source_url is empty."),
)
GATED_ACCESS = ("free-login", "partner-portal", "customer-portal", "nda", "sales-contact")
ALGORITHM_FAMILY = vocab(
    ("lattice", "Lattice", "ML-KEM, ML-DSA, FN-DSA and pre-standard Kyber, Dilithium, Falcon."),
    ("hash-based", "Hash-based", "SLH-DSA, LMS, XMSS."),
    ("code-based", "Code-based", "HQC and other code-based KEMs."),
    ("mixed", "Mixed", "More than one family on the row."),
    ("n/a", "Not applicable", "No PQC algorithm on the row, or a mechanism such as preshared keys."),
    ("unknown", "Unknown", "The sources do not say."),
)
HYBRID = vocab(
    ("yes", "Hybrid", "PQC combined with a classical algorithm, such as X25519MLKEM768."),
    ("no", "PQC only", "PQC with no classical component."),
    ("n/a", "Not applicable", "No PQC feature on the row."),
    ("unknown", "Unknown", "The sources do not say."),
)
CRYPTO_AGILITY = vocab(
    ("field-updatable", "Software or firmware update", "The algorithm can change through a software or firmware update."),
    ("hardware-bound", "New hardware needed", "Changing the algorithm needs new hardware."),
    ("n/a", "Not applicable", "No PQC feature on the row."),
    ("unknown", "Unknown", "The sources do not say."),
)
SOURCE_TYPE = vocab(
    ("vendor-docs", "Vendor docs", "The vendor's own documentation, release notes, datasheets or support pages."),
    ("vendor-announcement", "Vendor announcement", "The vendor's blog, press release, news or event material."),
    ("third-party", "Third party", "Anyone else: trade press, partners, resellers, standards bodies, NIST certificates."),
)
UPGRADE_PATH = vocab(
    ("enable-setting", "Turn on a setting", "The installed version has it; a setting or policy turns it on."),
    ("software-update", "Software update", "A software, OS or service update brings it."),
    ("firmware-update", "Firmware update", "A firmware update brings it to installed hardware."),
    ("replace-hardware", "New hardware needed", "Installed hardware will not get it; a newer model or generation is needed."),
    ("end-of-life", "End of life", "The product or model is end-of-life or end-of-sale and will not get it. "
     "An older release of a product that is still supported is not end-of-life."),
    ("none-announced", "None announced", "The vendor has announced no way to get it."),
    ("unknown", "Unknown", "The sources do not say."),
)
NO_UPGRADE = ("replace-hardware", "end-of-life")
# A not-supported row is gear or a platform that cannot run the release that carries
# PQC. Its notes start with its basis and its upgrade_path is replace-hardware or
# end-of-life. An older version that can update in place, or a row inferred from
# absence (a model missing from a list, a blank table cell), is none-found instead.
NOT_SUPPORTED_BASIS = (
    "Basis: the vendor states it.",
    "Basis: the vendor's end-of-life or end-of-sale notice.",
)
PQC_KEY_EXCHANGE = vocab(
    ("yes", "Post-quantum ready", "Session keys come from ML-KEM, alone or in a hybrid with a classical algorithm."),
    ("no", "Classical only", "Session keys come from classical key exchange only, whatever the bulk cipher. "
                             "AES-256 over classical key exchange is not post-quantum ready."),
    ("non-standard-pqc", "Post-quantum, not ML-KEM", "A post-quantum key exchange that is not ML-KEM: a draft Kyber "
                                     "group, or a KEM that is not a NIST standard, such as NTRU Prime "
                                     "(sntrup761x25519, OpenSSH's long-standing default). It does not interoperate "
                                     "with ML-KEM peers and does not meet the ML-KEM test."),
    ("n/a", "Not applicable", "No key exchange on the row, such as firmware signing."),
    ("unknown", "Not stated", "The sources do not say."),
)
IMPLEMENTATION = vocab(
    ("hardware", "Hardware", "PQC runs in dedicated hardware, such as a crypto engine or ASIC."),
    ("software", "Software", "PQC runs in software on general-purpose CPUs; it can cut throughput. Put published performance figures in notes."),
    ("n/a", "Not applicable", "No PQC feature on the row."),
    ("unknown", "Unknown", "The sources do not say."),
)
CATEGORY = vocab(
    ("Networking", "Networking", "Switches, routers, wireless, optical, SD-WAN and WAN edge."),
    ("Network security", "Network security", "Firewalls, VPN gateways and secure access."),
    ("Application delivery", "Application delivery", "Load balancers, CDNs and web application firewalls."),
    ("DNS and network services", "DNS and network services", "DNS, DHCP and IP address management."),
    ("Servers", "Servers", "Server hardware and its management controllers."),
    ("Storage", "Storage", "Block, file and object storage."),
    ("Backup", "Backup", "Backup and recovery software, services and appliances."),
    ("Virtualization", "Virtualization", "Hypervisors, hyperconverged platforms and virtual desktops."),
    ("Operating systems", "Operating systems", "Server and client operating systems."),
    ("Cloud", "Cloud", "Public cloud platforms and cloud services."),
    ("Endpoint security", "Endpoint security", "Endpoint detection and response, antivirus and workload protection."),
    ("Endpoint management", "Endpoint management", "Device management and IT operations tools."),
    ("Security operations", "Security operations", "SIEM, managed detection and response, and security testing."),
    ("Security tools", "Security tools", "Vulnerability, exposure and asset management."),
    ("Data security", "Data security", "Data discovery, classification and protection."),
    ("Email security", "Email security", "Email filtering and protection."),
    ("Security awareness", "Security awareness", "Security training and phishing simulation."),
    ("Identity", "Identity", "Identity providers, access management and privileged access."),
    ("Key management", "Key management", "Hardware security modules, key managers and secrets managers."),
    ("Certificates", "Certificates", "Certificate authorities, PKI and certificate lifecycle management."),
    ("Libraries and clients", "Libraries and clients", "Cryptographic libraries, SSH, browsers and language runtimes."),
    ("OT and IoT security", "OT and IoT security", "Industrial, IoT and medical device security."),
    ("Physical security", "Physical security", "Cameras, sensors and access control."),
    ("Healthcare technology", "Healthcare technology", "Clinical and healthcare systems."),
    ("Messaging", "Messaging", "Secure messaging and collaboration."),
    ("File transfer", "File transfer", "Managed file transfer and B2B integration."),
    ("Developer tools", "Developer tools", "Source control, CI/CD, artifact repositories and code security scanning."),
    ("Databases", "Databases", "Database software and services."),
    ("PCs and printers", "PCs and printers", "Business PCs and printers."),
)
STATUS = vocab(
    ("shipping", "Shipping in part", "At least one generally available product has a PQC feature. Detection tooling does not count."),
    ("plans", "Planned or in preview", "No generally available PQC feature, but a preview or an announced plan."),
    ("detection", "Detection tooling only", "Sells tooling that finds classical cryptography, but no PQC was found in the products themselves."),
    ("none", "No public position found", "No PQC feature, plan or detection tooling found in public sources."),
)
VOCABULARIES = OrderedDict([
    ("feature_area", FEATURE_AREA), ("default_state", DEFAULT_STATE),
    ("fips_interaction", FIPS_INTERACTION), ("availability", AVAILABILITY),
    ("source_access", SOURCE_ACCESS), ("algorithm_family", ALGORITHM_FAMILY),
    ("hybrid", HYBRID), ("crypto_agility", CRYPTO_AGILITY), ("source_type", SOURCE_TYPE),
    ("upgrade_path", UPGRADE_PATH), ("pqc_key_exchange", PQC_KEY_EXCHANGE), ("implementation", IMPLEMENTATION),
])
# Columns that describe a PQC feature; n/a on a row with no PQC feature.
FEATURE_DETAIL = ("algorithm_family", "hybrid", "crypto_agility", "fips_interaction", "implementation")

# pqc_algorithms names: (family, hybrid, standing, meaning).
# standing: standard | pre-standard (an older draft that does not interoperate
# with the final standard) | not-nist (not a NIST standard) | mechanism.
ALGORITHMS = OrderedDict([
    ("ML-KEM-512", ("lattice", False, "standard", "ML-KEM parameter set 512 (FIPS 203).")),
    ("ML-KEM-768", ("lattice", False, "standard", "ML-KEM parameter set 768 (FIPS 203).")),
    ("ML-KEM-1024", ("lattice", False, "standard", "ML-KEM parameter set 1024 (FIPS 203).")),
    ("ML-KEM", ("lattice", False, "standard", "ML-KEM, parameter set not stated.")),
    ("X25519MLKEM768", ("lattice", True, "standard", "Hybrid TLS 1.3 group: X25519 plus ML-KEM-768.")),
    ("SecP256r1MLKEM768", ("lattice", True, "standard", "Hybrid TLS 1.3 group: P-256 plus ML-KEM-768.")),
    ("SecP384r1MLKEM1024", ("lattice", True, "standard", "Hybrid TLS 1.3 group: P-384 plus ML-KEM-1024.")),
    ("mlkem768x25519-sha256", ("lattice", True, "standard", "Hybrid SSH key exchange: ML-KEM-768 plus X25519.")),
    ("hybrid-ML-KEM", ("lattice", True, "standard", "Hybrid key exchange with ML-KEM; the exact combination is not named.")),
    ("composite-ML-KEM", ("lattice", True, "standard", "Composite ML-KEM (IETF draft): ML-KEM bound to a classical algorithm.")),
    ("ML-DSA-44", ("lattice", False, "standard", "ML-DSA parameter set 44 (FIPS 204).")),
    ("ML-DSA-65", ("lattice", False, "standard", "ML-DSA parameter set 65 (FIPS 204).")),
    ("ML-DSA-87", ("lattice", False, "standard", "ML-DSA parameter set 87 (FIPS 204).")),
    ("ML-DSA", ("lattice", False, "standard", "ML-DSA, parameter set not stated.")),
    ("HashML-DSA", ("lattice", False, "standard", "Pre-hash ML-DSA (FIPS 204).")),
    ("composite-ML-DSA", ("lattice", True, "standard", "Composite ML-DSA (IETF draft): ML-DSA bound to a classical signature.")),
    ("FN-DSA", ("lattice", False, "standard", "FN-DSA, the Falcon-based signature standard (FIPS 206).")),
    ("SLH-DSA", ("hash-based", False, "standard", "SLH-DSA (FIPS 205); name the parameter set in notes.")),
    ("LMS", ("hash-based", False, "standard", "LMS or HSS (NIST SP 800-208).")),
    ("XMSS", ("hash-based", False, "standard", "XMSS (NIST SP 800-208).")),
    ("XMSS^MT", ("hash-based", False, "standard", "XMSS^MT (NIST SP 800-208).")),
    ("HQC", ("code-based", False, "standard", "HQC, the code-based KEM NIST selected in 2025.")),
    ("Kyber-512", ("lattice", False, "pre-standard", "Third-round Kyber submission; does not interoperate with ML-KEM.")),
    ("Kyber-768", ("lattice", False, "pre-standard", "Third-round Kyber submission; does not interoperate with ML-KEM.")),
    ("Kyber-1024", ("lattice", False, "pre-standard", "Third-round Kyber submission; does not interoperate with ML-KEM.")),
    ("Kyber", ("lattice", False, "pre-standard", "Kyber, parameter set not stated; does not interoperate with ML-KEM.")),
    ("X25519Kyber768", ("lattice", True, "pre-standard", "Draft hybrid TLS group X25519Kyber768Draft00; does not interoperate with X25519MLKEM768.")),
    ("Dilithium2", ("lattice", False, "pre-standard", "Third-round Dilithium submission; does not interoperate with ML-DSA.")),
    ("Dilithium3", ("lattice", False, "pre-standard", "Third-round Dilithium submission; does not interoperate with ML-DSA.")),
    ("Dilithium5", ("lattice", False, "pre-standard", "Third-round Dilithium submission; does not interoperate with ML-DSA.")),
    ("Dilithium", ("lattice", False, "pre-standard", "Dilithium, parameter set not stated; does not interoperate with ML-DSA.")),
    ("Falcon", ("lattice", False, "pre-standard", "Third-round Falcon submission; the standard version is FN-DSA.")),
    ("SPHINCS+", ("hash-based", False, "pre-standard", "Third-round SPHINCS+ submission; does not interoperate with SLH-DSA.")),
    ("FrodoKEM", ("lattice", False, "not-nist", "FrodoKEM; not a NIST standard.")),
    ("NTRU-Prime", ("lattice", False, "not-nist", "NTRU Prime (sntrup761); not a NIST standard.")),
    ("sntrup761x25519-sha512", ("lattice", True, "not-nist", "Hybrid SSH key exchange: sntrup761 plus X25519.")),
    ("BIKE", ("code-based", False, "not-nist", "BIKE; not a NIST standard.")),
    ("Classic-McEliece", ("code-based", False, "not-nist", "Classic McEliece; not a NIST standard.")),
    ("PPK", ("n/a", False, "mechanism", "Post-quantum preshared keys for IKEv2 (RFC 8784); symmetric, no PQC algorithm.")),
    ("QKD", ("n/a", False, "mechanism", "Quantum key distribution key delivery, such as ETSI GS QKD 014; not a PQC algorithm.")),
])

def is_draft_kyber(token):
    return token.startswith("Kyber") or token == "X25519Kyber768"


def is_key_exchange(token):
    """True for ML-KEM names, alone or in a hybrid. Under the key-exchange test only ML-KEM makes
    session keys post-quantum ready; draft Kyber and NTRU Prime are non-standard-pqc."""
    return "ML-KEM" in token or "MLKEM" in token or token.startswith("mlkem")


# Post-quantum KEMs that are not ML-KEM. Commvault's hqc256 is the pre-standard OQS version of HQC.
OTHER_KEMS = ("NTRU-Prime", "sntrup761x25519-sha512", "HQC", "FrodoKEM", "BIKE", "Classic-McEliece")


def is_other_pq_kem(token):
    return is_draft_kyber(token) or token in OTHER_KEMS


NON_STANDARD_SAID = re.compile(r"not ML-KEM|non-standard|pre-standard|draft", re.I)


FAMILY_EXAMPLES = {"lattice": "ML-KEM, ML-DSA", "hash-based": "SLH-DSA, LMS, XMSS", "code-based": "HQC"}

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https?://[^\s/$.?#][^\s]*$")
PARTNER_RE = re.compile(r"^(?P<org>[^;]+); (?P<role>[^;]+); (?P<date>\d{4}-\d{2}-\d{2}); (?P<issue>https://\S+)$")
PRICE_RE = re.compile(r"[$€£¥]\s?\d|\b(?:USD|EUR|GBP)\s?\d", re.I)
LEAK_PHRASES = ("company confidential", "strictly confidential", "confidential and proprietary",
                "internal use only", "do not distribute", "not for distribution", "under nda:")
# Names and phrases that never appear in a public file. Each is stored as the first 16 hex digits of the
# SHA-256 of the lowercased phrase (one to three words), so this list does not publish them.
BLOCKED_PHRASES = frozenset((
    "78193ef266c1e3c2", "f2e40fc1edb72ee9", "bf24385098410391", "4adbc04d486a9a51", "eeb42dbc4cb728cd",
    "adeb6947975a1160", "b2a8da1e1bfadc73", "f78a05cdbf45fd86", "04fa65e837bde216", "16ed7009025b1583",
    "55db4960be00f0c4", "a625159d18da5718", "7813670ff886c2f9", "9fbc2f5bed66bad3", "0ebfb5930f5fd720",
    "dcb638cc2e546207", "a286a4f91749cdf5", "c81e6659fd0ec9f4", "bf83c5d97e9024ca", "fe9a4c74d6c64b47",
    "f048d3a1db7ae4e1",
))
WORD_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
DATE_WORDS = (r"(?:(?:January|February|March|April|May|June|July|August|September|October|November|December|"
              r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.? \d|20\d\d-\d\d-\d\d|\d{1,2}/\d{1,2}/20\d\d)")
# A public file states what a source says, never how a page was found, opened or read. Each class below is
# matched case-insensitively outside URLs and quotations. "everywhere" classes also apply to the README,
# docs, generated pages and GitHub templates; "data" classes apply to the data values only.
RESEARCH_CLASSES = (
    ("page retrieval", "everywhere", re.compile(
        r"\b(?:web ?fetch|firecrawl|playwright|headless|wget|scrap(?:e|ed|er|ers|ing)|crawl(?:ed|er|ers|ing)|"
        r"(?:un)?fetch(?:ed|es|ing|able)?)\b"
        r"|\b(?:bot|browser|cloudflare|captcha|waf|javascript|js) (?:challenge|check|checks|wall|interstitial|block|blocks|"
        r"blocked|blocking)\b"
        r"|\b(?:javascript|script|client)[- ](?:rendered|only)\b|\bsite shell\b|\bresearch (?:host|machine|tool|tools)\b"
        r"|\bautomated (?:clients?|access|requests?|retrieval|browsers?|readers?)\b"
        r"|\b(?:could not|couldn't|cannot|can't|did not|didn't|would not|wouldn't) (?:be )?(?:open|opened|load|loaded|"
        r"render|rendered|retrieve|retrieved)\b"
        r"|\b(?:could not|couldn't|cannot|can't) be (?:read|accessed)\b"
        r"|\b(?:was|were|is|are|be|been|not) (?:not )?(?:readable|retrievable)\b|\btimed out\b|\bdid not respond\b"
        r"|\b(?:returned|returns|showed|shows|gave|gives) no (?:readable )?(?:content|text|body)\b"
        r"|\bdid not return (?:readable )?(?:content|text)\b", re.I)),
    ("search-engine evidence", "everywhere", re.compile(
        r"\bsearch(?:ed|es|ing)?\b|\bsnippets?\b|\bexcerpts?\b", re.I)),
    ("research log", "data", re.compile(
        r"\b(?:re-?)?opened\b|\b(?:re-?)?checked\b|\bre-?(?:read|verified)\b"
        r"|\b(?:was|were|been|being|page|pages|source|sources|document|documents|nothing|copy|guide|guides|PDF|PDFs) read\b"
        r"|(?<!do )(?<!Do )\bnot read\b|\bread (?:on|in full|at|from|by|via|again)\b|\(read\b"
        r"|\b(?:confirmed|verified|seen|viewed|accessed|retrieved|reviewed)(?: again)? (?:on|in) (?:the )?(?:page|site)\b"
        r"|\b(?:confirmed|verified|read|accessed|viewed|retrieved|reviewed)(?: again)? (?:on )?" + DATE_WORDS +
        r"|\bnothing (?:found|read)\b|\bfound nothing\b|\bnot (?:signed in|citable)\b|\bper (?:the )?rules\b"
        r"|\bcharacters (?:of|were)\b|\b(?:this|that|same|next|earlier|later|previous) (?:session|pass|sweep)\b"
        r"|\bseen (?:only )?in\b|\bnot (?:individually|separately) (?:opened|read|checked)\b"
        r"|\bprobed\b|\b(?:was|were) not tested\b|(?:^|[.;]\s+)not tested\b"
        r"|\bsitemaps?\b|\bscanned (?:all|every|\d)|\b(?:docs?|pages|sources|documents|sites?|URLs?) scanned\b"
        r"|\bgrep(?:ped|ping|s)?\b|\b(?:zero|no) hits\b|\bno matches\b|\blooked (?:at|for|through|up)\b"
        r"|\btext-extract\w*|\b(?:text|PDF) extraction\b|\bextracted (?:page )?text\b|\btext (?:was|were) extracted\b"
        r"|\bdownloaded (?:PDF|copy|file)\b"
        r"|\b(?:page|content|text|copy)(?: content)? (?:was|were|is) (?:partly )?truncated\b|\btruncated in (?:the )?(?:\w+ )?text\b"
        r"|\bnot (?:been )?reviewed\b|\breviewed (?:in full|against)\b|\b(?:in|as of|for|during) this check\b"
        r"|\b(?:no )?content read\b|\bnot tried\b|\breturned only\b|\bURL patterns?\b|\bnot located\b"
        r"|\b(?:could not|couldn't|cannot|can't) (?:be )?locate[d]?\b|\bverified by (?:a )?packet capture\b"
        r"|\b30[0-8][- ]redirect\w*", re.I)),
    ("first person", "data", re.compile(r"\b(?:[Ww]e|[Oo]urs?|us)\b")),
    ("process marker", "everywhere", re.compile(
        r"\bround[- ][1-9]\b|\bthis round\b|\baddendum\b|\bwording (?:note|check)s?\b", re.I)),
    ("status code", "everywhere", re.compile(
        r"\bhttp (?:status |error |code )?[1-5]\d\d\b|\b(?:returned|returns|return|gave|gives|got|showed|shows) (?:an? )?(?:http )?[45]\d\d\b"
        r"|\b[45]\d\d (?:error|response|status|redirect)\b|\berror [45]\d\d\b", re.I)),
    ("first person", "everywhere", re.compile(
        r"\bI(?:'m|'ve|'d|'ll)\b|\b(?:my|me|mine|myself)\b|\b(?:is|are) ours\b"
        r"|\b(?:I|[Ww]e) (?:could|couldn't|can't|cannot|found|opened|checked|searched|read|tried|fetched|saw|did|"
        r"didn't|treat|treated|think|believe|marked|used|got|confirmed|looked|infer|inferred|assume|assumed|counted|"
        r"left|kept|recorded|graded|chose|picked|took|wrote|added|removed)\b"
        r"|\b[Oo]ur (?:inference|assessment|reading|check|checks|view|judgment|interpretation|search|searches|"
        r"research|count|grade|grading)\b")),
    ("work item id", "everywhere", re.compile(r"\b[a-z]-0\d{3}\b")),
)
COLUMN_NAME_RE = re.compile(r"\bgate URL\b|\b(?:%s)\b" % "|".join(c for c in COLUMNS if "_" in c))
QUOTE_RE = re.compile(r"\"[^\"]*\"|(?<![\w'])'[^']+'(?![\w'])")
# A claim check quotes the claim and the vendor's documentation, then stops: no conclusion, instruction,
# ruling or judgment outside the quotes.
CLAIM_VERDICT_RE = re.compile(
    r"[,;:]\s*so\b|\b(?:therefore|thus|hence)\b|\bwhich means\b"
    r"|\b(?:do not|don't|never|should not|shouldn't) (?:read|assume|treat|rely|count|take|expect|consider|interpret)\b"
    r"|\b(?:treat|read|count|take|consider|interpret|regard) (?:it|this|them|that|these|those|availability|support)"
    r"(?: \w+)? as\b|\bshould (?:not )?be (?:read|treated|taken|counted|considered)\b"
    r"|\b(?:this|it|that|which) is (?:only |just )?(?:a|an) (?:\w+ ){0,2}(?:statement|wording|claim|direction|plan|"
    r"roadmap|status|label|promise|goal|intent)\b"
    r"|,\s*not (?:a|an|the|verified|evidence|proof|availability|support|shipping|by)\b|\bis not (?:a|an|evidence|proof)\b"
    r"|\bnot evidence\b|\b(?:overstat\w*|imply|implies|implying|markets|marketing|real feature|does nothing|"
    r"mitigates nothing|protects? no|neutraliz\w*|only means|only holds|lags?|misleading|exaggerat\w*|hype|vague|"
    r"stale|useless|pitch|gloss\w*|merely|unproven)\b", re.I)
# Vendor names and titles that one of the classes above would match.
PROCESS_ALLOWED = ("Information Security Addendum",)
TEXT_URL_RE = re.compile(r"https?://\S+|\b[\w.-]+\.(?:com|net|org|io|gov|edu|co|de|jp|uk)/\S*")
PUBLIC_DOCS = ("README.md", "CONTRIBUTING.md", "GAPS.md", "docs", "vendors", ".github")
MAINTAINER_RE = re.compile(r"^Maintained by [A-Z][A-Za-z ]+\.")
EARLIEST_CHECK = datetime.date(2024, 1, 1)


class Problems:
    def __init__(self):
        self.items = []

    def add(self, where, message):
        self.items.append("%s: %s" % (where, message))

    def __bool__(self):
        return bool(self.items)


def rel(path):
    try:
        return str(Path(path).resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


# ---------------------------------------------------------------- CSV I/O

def csv_text(header, rows):
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow([row.get(c, "") for c in header])
    return buf.getvalue()


def read_csv(path):
    text = Path(path).read_text(encoding="utf-8")
    reader = csv.reader(io.StringIO(text))
    try:
        header = next(reader)
    except StopIteration:
        return text, [], []
    rows = []
    for line_no, values in enumerate(reader, start=2):
        rows.append((line_no, values))
    return text, header, rows


def load_registry(problems):
    where = rel(REGISTRY)
    if not REGISTRY.exists():
        problems.add(where, "missing")
        return OrderedDict()
    text, header, raw = read_csv(REGISTRY)
    if header != REGISTRY_COLUMNS:
        problems.add(where, "header must be: " + ",".join(REGISTRY_COLUMNS))
        return OrderedDict()
    registry = OrderedDict()
    names = set()
    for line_no, values in raw:
        if len(values) != len(REGISTRY_COLUMNS):
            problems.add("%s:%d" % (where, line_no), "expected %d values, found %d" % (len(REGISTRY_COLUMNS), len(values)))
            continue
        entry = dict(zip(REGISTRY_COLUMNS, values))
        slug = entry["slug"]
        if not SLUG_RE.match(slug):
            problems.add("%s:%d" % (where, line_no), "slug %r: use lowercase letters, digits and single hyphens" % slug)
        if slug in registry:
            problems.add("%s:%d" % (where, line_no), "duplicate slug %r" % slug)
        if not entry["vendor"].strip() or not entry["category"].strip():
            problems.add("%s:%d" % (where, line_no), "vendor and category are required")
        categories = split_list(entry["category"])
        bad = [c for c in categories if c not in CATEGORY]
        if bad or len(categories) > 3 or (categories and entry["category"] != "; ".join(categories)):
            problems.add("%s:%d" % (where, line_no), "category %r: one to three of %s, separated by '; '"
                         % (entry["category"], ", ".join(CATEGORY)))
        for domain in split_list(entry["domains"]):
            if not re.match(r"^[a-z0-9.-]+\.[a-z]{2,}(/[A-Za-z0-9._~-]+)*$", domain):
                problems.add("%s:%d" % (where, line_no), "domain %r: write a host name such as example.com" % domain)
        for column in ("vendor", "category", "scope"):
            check_text("%s:%d" % (where, line_no), column, entry[column], problems)
        key = entry["vendor"].strip().lower()
        if key in names:
            problems.add("%s:%d" % (where, line_no), "duplicate vendor %r" % entry["vendor"])
        names.add(key)
        registry[slug] = entry
    canonical = csv_text(REGISTRY_COLUMNS, sorted(registry.values(), key=lambda e: e["slug"]))
    if not problems and text != canonical:
        problems.add(where, "not in canonical form (sorted by slug, LF line ends); run: python3 tools/build.py fmt")
    return registry


# ---------------------------------------------------------- algorithm names

def split_list(value):
    return [part.strip() for part in value.split(";") if part.strip()]


def algorithm_family(tokens):
    families = {ALGORITHMS[t][0] for t in tokens if t in ALGORITHMS and ALGORITHMS[t][0] != "n/a"}
    if not families:
        return None
    return families.pop() if len(families) == 1 else "mixed"


# Patterns that map the names contributors and vendors write onto pqc_algorithms.
# Earlier patterns consume their text first, so a hybrid group is not also
# read as a bare ML-KEM.
_KEM = r"ml[\s_-]*kem"
_DSA = r"ml[\s_-]*dsa"
EXTRACTORS = [
    (r"x25519[\s_+-]*" + _KEM + r"[\s_-]*768", lambda m: ["X25519MLKEM768"]),
    (r"(?:secp256r1|p-?256)[\s_+-]*" + _KEM + r"[\s_-]*768", lambda m: ["SecP256r1MLKEM768"]),
    (r"(?:secp384r1|p-?384)[\s_+-]*" + _KEM + r"[\s_-]*1024", lambda m: ["SecP384r1MLKEM1024"]),
    (r"mlkem768x25519-sha256", lambda m: ["mlkem768x25519-sha256"]),
    (r"sntrup761x25519-sha512", lambda m: ["sntrup761x25519-sha512"]),
    (r"(?:x25519|x448|p-?256|p-?384|p-?521|secp\d+r1)[\s_+-]*" + _KEM + r"[\s_-]*\d+", lambda m: ["hybrid-ML-KEM"]),
    (r"x25519[\s_+-]*(?:\+\s*)?kyber[\s_-]*768", lambda m: ["X25519Kyber768"]),
    (r"composite[\s_-]*" + _KEM, lambda m: ["composite-ML-KEM"]),
    (r"composite[\s_-]*" + _DSA, lambda m: ["composite-ML-DSA"]),
    (r"hash[\s_-]*" + _DSA, lambda m: ["HashML-DSA"]),
    (_KEM + r"[\s_-]*\(?\s*(?:512|768|1024)(?:\s*[/,]\s*(?:512|768|1024))*",
     lambda m: ["ML-KEM-" + n for n in re.findall(r"512|768|1024", m.group(0))]),
    (_KEM, lambda m: ["ML-KEM"]),
    (_DSA + r"[\s_-]*\(?\s*(?:44|65|87)(?:\s*[/,]\s*(?:44|65|87))*",
     lambda m: ["ML-DSA-" + n for n in re.findall(r"44|65|87", m.group(0))]),
    (_DSA, lambda m: ["ML-DSA"]),
    (r"fn[\s_-]*dsa", lambda m: ["FN-DSA"]),
    (r"slh[\s_-]*dsa", lambda m: ["SLH-DSA"]),
    (r"xmss\s*\^?\s*mt", lambda m: ["XMSS^MT"]),
    (r"\bxmss\b", lambda m: ["XMSS"]),
    (r"\blms\b|\bhss\b|leighton[\s-]*micali", lambda m: ["LMS"]),
    (r"sphincs\+?", lambda m: ["SPHINCS+"]),
    (r"\bhqc", lambda m: ["HQC"]),
    (r"\bbike\b", lambda m: ["BIKE"]),
    (r"classic[\s_-]*mceliece", lambda m: ["Classic-McEliece"]),
    (r"frodo[\s_-]*kem", lambda m: ["FrodoKEM"]),
    (r"ntru[\s_-]*prime|sntrup\d+", lambda m: ["NTRU-Prime"]),
    (r"\bfips[\s-]*203\b", lambda m: ["ML-KEM"]),
    (r"\bfips[\s-]*204\b", lambda m: ["ML-DSA"]),
    (r"\bfips[\s-]*205\b", lambda m: ["SLH-DSA"]),
    (r"(?:crystals[\s_-]*)?kyber[\s_-]*(512|768|1024)", lambda m: ["Kyber-" + m.group(1)]),
    (r"(?:crystals[\s_-]*)?kyber", lambda m: ["Kyber"]),
    (r"(?:crystals[\s_-]*)?dilithium[\s_-]*([235])", lambda m: ["Dilithium" + m.group(1)]),
    (r"(?:crystals[\s_-]*)?dilithium", lambda m: ["Dilithium"]),
    (r"falcon", lambda m: ["Falcon"]),
    (r"rfc\s*8784|post-quantum pre-?shared key|\bppk\b", lambda m: ["PPK"]),
    (r"\bqkd\b|quantum key distribution", lambda m: ["QKD"]),
]
EXTRACTORS = [(re.compile(p, re.I), f) for p, f in EXTRACTORS]


# A name right after a negation ("not ML-KEM", "does not name ML-KEM", "no Kyber") is not on the row.
NEGATED = re.compile(r"\b(?:not|no|nor|without|never)\s+(?:[\w/-]+\s+){0,2}?"
                     r"(?:ml[\s_-]*(?:kem|dsa)[\w-]*|slh[\s_-]*dsa|fn[\s_-]*dsa|(?:crystals[\s_-]*)?(?:kyber|dilithium)[\w-]*|"
                     r"hqc\w*|falcon\w*|sphincs\+?|lms|xmss\w*|fips[\s-]*20[345]\b|(?:x25519|secp\d+r1|p-?\d{3})[\s_+-]*ml[\s_-]*kem[\w-]*)", re.I)


def extract_algorithms(text):
    """Return pqc_algorithms names found in free text, in canonical order."""
    work = NEGATED.sub(lambda m: " " * len(m.group(0)), text)
    found = []
    for pattern, make in EXTRACTORS:
        def take(m):
            found.extend(make(m))
            return " " * len(m.group(0))
        work = pattern.sub(take, work)
    if re.search(r"hybrid", text, re.I) and any(t.startswith("ML-KEM") for t in found) \
            and not any(ALGORITHMS[t][1] for t in found):
        found.append("hybrid-ML-KEM")
    return canonical_tokens(found)


# A generic name adds nothing when a specific name of the same algorithm is listed.
GENERIC = {
    "ML-KEM": lambda t: t != "ML-KEM" and is_key_exchange(t),
    "hybrid-ML-KEM": lambda t: t != "hybrid-ML-KEM" and is_key_exchange(t) and ALGORITHMS[t][1],
    "ML-DSA": lambda t: t.startswith("ML-DSA-"),
    "Kyber": lambda t: t != "Kyber" and is_draft_kyber(t),
    "Dilithium": lambda t: t.startswith("Dilithium") and t != "Dilithium",
    "NTRU-Prime": lambda t: t == "sntrup761x25519-sha512",
}


def canonical_tokens(tokens):
    """Known names in canonical order, without duplicates or generic names a specific one covers."""
    found = set(t for t in tokens if t in ALGORITHMS)
    found = {t for t in found if not (t in GENERIC and any(GENERIC[t](o) for o in found))}
    order = list(ALGORITHMS)
    return sorted(found, key=order.index)


# ------------------------------------------------------------- validation

def check_text(where, column, value, problems, data=True):
    if PRICE_RE.search(value):
        problems.add(where, "%s looks like it holds a price; prices never go in this repo" % column)
    lowered = value.lower()
    for phrase in LEAK_PHRASES:
        if phrase in lowered:
            problems.add(where, "%s contains %r; only public facts go in this repo" % (column, phrase))
    for label, word in research_notes(value, data=data, claim_check=(column == "claim_check")):
        problems.add(where, "%s contains %r (%s); state the public fact instead" % (column, word, label))


def blocked_phrases(text):
    """The phrases in text that BLOCKED_PHRASES lists."""
    words = WORD_RE.findall(text.lower())
    found = set()
    for size in (1, 2, 3):
        for i in range(len(words) - size + 1):
            phrase = " ".join(words[i:i + size])
            if hashlib.sha256(phrase.encode()).hexdigest()[:16] in BLOCKED_PHRASES:
                found.add(phrase)
    return found


def research_notes(text, data=True, claim_check=False):
    """(class, matched text) for each research note or internal name in text. URLs, vendor titles and, for
    the research classes, quotations are left out."""
    text = TEXT_URL_RE.sub(" ", text)
    for title in PROCESS_ALLOWED:
        text = text.replace(title, " ")
    found = {("internal name", phrase) for phrase in blocked_phrases(text)}
    unquoted = QUOTE_RE.sub(" ", text)
    for label, scope, pattern in RESEARCH_CLASSES:
        if data or scope == "everywhere":
            found |= {(label, m.group(0)) for m in pattern.finditer(unquoted)}
    if data:
        found |= {("column name in prose", m.group(0)) for m in COLUMN_NAME_RE.finditer(text)}
    if claim_check:
        found |= {("verdict in a claim check", m.group(0)) for m in CLAIM_VERDICT_RE.finditer(unquoted)}
    return sorted(found)


def check_docs(problems):
    """The README, docs, generated pages and GitHub templates hold no research notes or internal names."""
    paths = []
    for name in PUBLIC_DOCS:
        path = ROOT / name
        if path.is_dir():
            paths += sorted(p for p in path.rglob("*") if p.suffix in (".md", ".yml", ".yaml"))
        elif path.exists():
            paths.append(path)
    for path in paths:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            line = MAINTAINER_RE.sub(" ", line)
            where = "%s:%d" % (rel(path), number)
            for label, word in research_notes(line, data=False):
                problems.add(where, "contains %r (%s)" % (word, label))
            lowered = line.lower()
            for phrase in LEAK_PHRASES:
                if phrase in lowered:
                    problems.add(where, "contains %r; only public facts go in this repo" % phrase)


def check_date(where, column, value, problems):
    if not DATE_RE.match(value):
        problems.add(where, "%s %r: use YYYY-MM-DD" % (column, value))
        return
    try:
        day = datetime.date.fromisoformat(value)
    except ValueError:
        problems.add(where, "%s %r is not a real date" % (column, value))
        return
    if day < EARLIEST_CHECK or day > datetime.date.today() + datetime.timedelta(days=1):
        problems.add(where, "%s %s is out of range" % (column, value))


def has_pqc_feature(row):
    """True unless the row is nothing found, not supported, or detection tooling."""
    return row["availability"] not in NO_FEATURE and row["feature_area"] != "crypto-inventory"


# min_version holds the first version or release that has the feature. Words that
# explain where a version came from belong in notes.
MIN_VERSION_MAX = 80
MIN_VERSION_NARRATIVE = re.compile(r"\b(?:page|docs?|documented|per|says|listed|not stated|unverified|login|"
                                   r"is|are|was|were|current|latest)\b", re.I)


def validate_row(where, row, vendor_name, problems):
    for column in COLUMNS:
        if column not in URL_COLUMNS:
            check_text(where, column, row[column], problems)
    if row["vendor"] != vendor_name:
        problems.add(where, "vendor %r must match data/registry.csv (%r)" % (row["vendor"], vendor_name))
    for column in ("product_line", "customer_action"):
        if not row[column].strip():
            problems.add(where, "%s is required" % column)
    for column, values in VOCABULARIES.items():
        if column == "source_type" and not row["source_url"] and not row[column]:
            continue
        if row[column] not in values:
            problems.add(where, "%s %r: use one of %s" % (column, row[column], ", ".join(values)))
    check_date(where, "checked_date", row["checked_date"], problems)
    version = row["min_version"]
    if version and (len(version) > MIN_VERSION_MAX or MIN_VERSION_NARRATIVE.search(version)):
        problems.add(where, "min_version holds the first version or release that has the feature, such as "
                            "'IOS XE 26.1.1'; move explanations and where it came from to notes")

    availability = row["availability"]
    access = row["source_access"]
    url = row["source_url"]
    for column in URL_COLUMNS:
        if row[column] and not URL_RE.match(row[column]):
            problems.add(where, "%s %r is not one http(s) URL" % (column, row[column]))
    if access == "none-found" and url:
        problems.add(where, "source_access none-found needs an empty source_url")
    if access != "none-found" and not url:
        problems.add(where, "source_access %s needs a source_url (for a gated source, the gate's URL)" % access)
    if availability != "none-found" and access != "public" and not row["partner_confirmed"]:
        problems.add(where, "a %s row needs a public source (or a partner confirmation)" % availability)

    tokens = split_list(row["pqc_algorithms"])
    unknown = [t for t in tokens if t not in ALGORITHMS]
    if unknown:
        problems.add(where, "pqc_algorithms: unknown name(s) %s; see docs/SCHEMA.md" % ", ".join(unknown))
    if tokens and row["pqc_algorithms"] != "; ".join(tokens):
        problems.add(where, "pqc_algorithms: separate names with '; '")
    if len(set(tokens)) != len(tokens):
        problems.add(where, "pqc_algorithms lists a name twice")
    if availability in NO_FEATURE and tokens:
        problems.add(where, "a %s row lists no pqc_algorithms; say what is missing in algorithms or notes" % availability)
    elif row["feature_area"] == "crypto-inventory" and tokens:
        problems.add(where, "a crypto-inventory row adds no PQC to the product, so it lists no pqc_algorithms; "
                            "name what the tool detects in algorithms or notes")
    known = [t for t in tokens if t in ALGORITHMS]
    family = algorithm_family(known)
    if family and row["algorithm_family"] != family:
        problems.add(where, "algorithm_family is %r but pqc_algorithms (%s) make it %r"
                     % (row["algorithm_family"], row["pqc_algorithms"], family))
    if any(ALGORITHMS[t][1] for t in known) and row["hybrid"] != "yes":
        problems.add(where, "pqc_algorithms include a hybrid name, so hybrid must be yes")
    mechanisms_only = bool(known) and all(ALGORITHMS[t][0] == "n/a" for t in known)
    if not has_pqc_feature(row):
        wrong = [c for c in FEATURE_DETAIL if row[c] != "n/a"]
        if wrong:
            kind = "detection tooling" if availability not in NO_FEATURE else availability
            problems.add(where, "a %s row has no PQC feature, so %s must be n/a" % (kind, ", ".join(wrong)))
    elif mechanisms_only:
        if row["algorithm_family"] not in ("n/a", "unknown"):
            problems.add(where, "PPK and QKD are not PQC algorithms; algorithm_family is n/a")
    else:
        wrong = [c for c in FEATURE_DETAIL if row[c] == "n/a"]
        if wrong:
            problems.add(where, "n/a is only for rows with no PQC feature (none-found, not-supported, crypto-inventory, "
                                "or only PPK or QKD); on this %s row write unknown in %s when the sources do not say"
                         % (availability, ", ".join(wrong)))

    exchange = row["pqc_key_exchange"]
    kem = [t for t in known if is_key_exchange(t)]
    other = [t for t in known if is_other_pq_kem(t)]
    if exchange == "non-standard-pqc":
        if not other or kem:
            problems.add(where, "pqc_key_exchange non-standard-pqc is for a post-quantum key exchange that is not "
                                "ML-KEM, such as draft Kyber or NTRU Prime; pqc_algorithms are %r" % row["pqc_algorithms"])
        if not NON_STANDARD_SAID.search(row["customer_action"]):
            problems.add(where, "a non-standard-pqc row says in customer_action that its key exchange is not ML-KEM")
    elif other and not kem and availability in ("ga", "preview") and exchange in ("yes", "no"):
        problems.add(where, "pqc_algorithms name a post-quantum key exchange that is not ML-KEM (%s), so "
                            "pqc_key_exchange is non-standard-pqc" % ", ".join(other))
    if exchange in ("yes", "non-standard-pqc") and not has_pqc_feature(row):
        problems.add(where, "pqc_key_exchange %s needs a PQC feature on the row; a %s row is no, n/a or unknown"
                     % (exchange, "detection tooling" if availability not in NO_FEATURE else availability))
    elif exchange == "yes" and not kem:
        problems.add(where, "pqc_key_exchange yes means session keys come from ML-KEM, alone or hybrid; name it in "
                            "algorithms and pqc_algorithms (now %r), or write unknown" % row["pqc_algorithms"])
    if exchange == "no" and kem and availability in ("ga", "preview"):
        problems.add(where, "pqc_algorithms name ML-KEM (%s), so pqc_key_exchange is not no" % ", ".join(kem))
    check = row["claim_check"]
    if check:
        if "\n" in check:
            problems.add(where, "claim_check is one sentence on one line")
        if not any(row[c] for c in URL_COLUMNS):
            problems.add(where, "claim_check needs the pages it describes in source_url, announcement_url or kb_url")

    path = row["upgrade_path"]
    if availability in NO_FEATURE and path == "enable-setting":
        problems.add(where, "a %s row has nothing to turn on, so upgrade_path is not enable-setting" % availability)
    if availability == "not-supported" and not row["notes"].startswith(NOT_SUPPORTED_BASIS):
        problems.add(where, "a not-supported row starts its notes with its basis, one of: %s Anything inferred from "
                            "absence is none-found." % " ".join(NOT_SUPPORTED_BASIS))
    if availability == "not-supported" and path not in NO_UPGRADE:
        problems.add(where, "a not-supported row's upgrade_path is replace-hardware or end-of-life; an older version "
                            "that can update in place is none-found, with software-update or none-announced")
    if availability == "announced" and path == "enable-setting":
        problems.add(where, "an announced feature is not released yet, so upgrade_path cannot be enable-setting")

    if row["partner_confirmed"]:
        match = PARTNER_RE.match(row["partner_confirmed"])
        if not match:
            problems.add(where, "partner_confirmed: use 'Organization; role; YYYY-MM-DD; https://github.com/.../issues/N'")
        else:
            check_date(where, "partner_confirmed date", match.group("date"), problems)


def load_vendor(path, registry, problems):
    where = rel(path)
    slug = path.stem
    if path.suffix != ".csv":
        problems.add(where, "vendor files end in .csv")
        return None
    if slug not in registry:
        problems.add(where, "slug %r is not in data/registry.csv" % slug)
        return None
    text, header, raw = read_csv(path)
    if header != COLUMNS:
        problems.add(where, "header must be: " + ",".join(COLUMNS))
        return None
    rows = []
    seen = set()
    for line_no, values in raw:
        loc = "%s:%d" % (where, line_no)
        if len(values) != len(COLUMNS):
            problems.add(loc, "expected %d values, found %d" % (len(COLUMNS), len(values)))
            continue
        row = OrderedDict(zip(COLUMNS, values))
        for column, value in row.items():
            if value != value.strip():
                problems.add(loc, "%s has leading or trailing spaces" % column)
        key = tuple(values)
        if key in seen:
            problems.add(loc, "duplicate row")
        seen.add(key)
        validate_row(loc, row, registry[slug]["vendor"], problems)
        rows.append(row)
    if not rows:
        problems.add(where, "no rows; a vendor with nothing found still has none-found rows")
    if text != csv_text(COLUMNS, rows) and len(rows) == len(raw):
        problems.add(where, "not in canonical CSV form; run: python3 tools/build.py fmt")
    return rows


def load_all():
    problems = Problems()
    registry = load_registry(problems)
    data = OrderedDict()
    files = sorted(DATA_DIR.glob("*")) if DATA_DIR.exists() else []
    for path in files:
        rows = load_vendor(path, registry, problems)
        if rows is not None:
            data[path.stem] = rows
    for slug in registry:
        if not (DATA_DIR / (slug + ".csv")).exists():
            problems.add(rel(REGISTRY), "%s has no data/vendors/%s.csv" % (slug, slug))
    return registry, data, problems


# ---------------------------------------------------------- derived views

def shipping_rows(rows):
    return [r for r in rows if r["availability"] == "ga" and r["feature_area"] != "crypto-inventory"]


def planned_rows(rows):
    return [r for r in rows if r["availability"] in ("preview", "announced") and r["feature_area"] != "crypto-inventory"]


def detection_rows(rows):
    return [r for r in rows if r["feature_area"] == "crypto-inventory" and r["availability"] not in NO_FEATURE]


def no_upgrade_rows(rows):
    """Rows that installed gear cannot be upgraded to: hardware first, then end of life, then the rest.
    A release that already has PQC is left out even when it is end of life."""
    picked = [r for r in rows if r["availability"] == "not-supported" or (
        r["upgrade_path"] in NO_UPGRADE and not (r["upgrade_path"] == "end-of-life" and has_pqc_feature(r)))]
    rank = {"replace-hardware": 0, "end-of-life": 1}
    return sorted(picked, key=lambda r: rank.get(r["upgrade_path"], 2))


def ready_rows(rows):
    return [r for r in rows if r["pqc_key_exchange"] == "yes"]


def not_ready_rows(rows):
    """Rows whose session keys do not come from ML-KEM: classical, or a post-quantum KEM that is not ML-KEM."""
    return [r for r in rows if r["pqc_key_exchange"] in ("no", "non-standard-pqc")]


def vendor_status(rows):
    if shipping_rows(rows):
        return "shipping"
    if planned_rows(rows):
        return "plans"
    if detection_rows(rows):
        return "detection"
    return "none"


def ordered_vendors(registry, data):
    order = list(STATUS)
    return sorted(data, key=lambda s: (order.index(vendor_status(data[s])), registry[s]["vendor"].lower()))


def label(vocabulary, value):
    return vocabulary[value]["label"] if value in vocabulary else value


def unique(items):
    out = []
    for item in items:
        if item and item not in out:
            out.append(item)
    return out


def name_list(names, limit=4):
    names = unique(names)
    shown, rest = (names, 0) if len(names) <= limit else (names[:limit], len(names) - limit)
    if not shown:
        return ""
    if rest:
        return ", ".join(shown) + " and %d more" % rest
    return shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + " and " + shown[-1]


def algorithm_text(row):
    return ", ".join(split_list(row["pqc_algorithms"]))


def models(row):
    return "; ".join(v for v in (row["model_or_series"], row["hardware_generation"], row["part_number"]) if v)


def product_name(row):
    m = models(row)
    return "%s (%s)" % (row["product_line"], m) if m else row["product_line"]


def top_level_items(text):
    """Split a model list on commas and semicolons that are not inside parentheses."""
    items, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        depth += (ch == "(") - (ch == ")")
        if depth == 0 and ch in ",;":
            items.append(text[start:i].strip())
            start = i + 1
    items.append(text[start:].strip())
    return [i for i in items if i]


def short_name(row, room=60):
    """Product line with the first models named, short enough for a summary line."""
    items = top_level_items(row["model_or_series"])
    if not items:
        return row["product_line"]
    shown = [items[0] if len(items[0]) <= room else re.sub(r"\s*\([^()]*\)", "", items[0])]
    for item in items[1:]:
        if len("; ".join(shown + [item])) > room:
            break
        shown.append(item)
    if len(shown) == 1 and shown[0].lower() in row["product_line"].lower():
        return row["product_line"]
    return "%s (%s%s)" % (row["product_line"], ", ".join(shown), " and more" if len(items) > len(shown) else "")


def third_party_only(rows):
    """Product lines whose generally available PQC rows rest only on third-party pages."""
    by_line = OrderedDict()
    for r in shipping_rows(rows):
        by_line.setdefault(r["product_line"], []).append(r["source_type"])
    return [pl for pl, types in by_line.items() if types and all(t == "third-party" for t in types)]


def available_now(slug, rows):
    parts = []
    ga = shipping_rows(rows)
    if ga:
        lines = OrderedDict()
        for r in ga:
            part = label(FEATURE_AREA, r["feature_area"])
            if algorithm_text(r):
                part += " with " + algorithm_text(r)
            if r["min_version"]:
                part += ", from " + r["min_version"]
            lines.setdefault(r["product_line"], [])
            if part not in lines[r["product_line"]]:
                lines[r["product_line"]].append(part)
        parts += ["%s: %s." % (pl, "; ".join(p)) for pl, p in list(lines.items())[:4]]
        if len(lines) > 4:
            parts.append("%d more product lines in vendors/%s.md." % (len(lines) - 4, slug))
    elif planned_rows(rows):
        parts.append("Nothing generally available. Planned or in preview: %s."
                     % name_list([r["product_line"] for r in planned_rows(rows)]))
    if detection_rows(rows):
        parts.append("Detection tooling, which adds no PQC: %s." % name_list([r["product_line"] for r in detection_rows(rows)]))
    return " ".join(parts) or "Nothing found in public sources."


def limits(rows):
    feature = [r for r in rows if r["availability"] in ("ga", "preview") and r["feature_area"] != "crypto-inventory"]
    out = []
    groups = [
        ("Opt-in on %s.", [r["product_line"] for r in feature if r["default_state"] == "opt-in"]),
        ("Off in FIPS mode on %s.", [r["product_line"] for r in feature if r["fips_interaction"] == "not-in-fips-mode"]),
        ("Waiting on FIPS validation: %s.", [r["product_line"] for r in rows if r["fips_interaction"] == "pending-validation"]),
        ("Can't be upgraded: %s.", [short_name(r) for r in no_upgrade_rows(rows)]),
    ]
    for template, names in groups:
        if names:
            out.append(template % name_list(names))
    classical = [r["product_line"] for r in rows if r["pqc_key_exchange"] == "no"]
    if classical:
        out.append("Key exchange not post-quantum ready on %s." % name_list(classical))
    other = [r["product_line"] for r in rows if r["pqc_key_exchange"] == "non-standard-pqc"]
    if other:
        out.append("Post-quantum key exchange that is not ML-KEM on %s." % name_list(other))
    checked = [r["product_line"] for r in rows if r["claim_check"]]
    if checked:
        out.append("Vendor wording checked against its documentation (claim check) on %s." % name_list(checked))
    pre = [r for r in feature if any(ALGORITHMS.get(t, ("", False, ""))[2] == "pre-standard"
                                     for t in split_list(r["pqc_algorithms"]))]
    if pre:
        out.append("Pre-standard algorithms that do not interoperate with the final standards on %s."
                   % name_list([r["product_line"] for r in pre]))
    third = third_party_only(rows)
    if third:
        out.append("Only third-party sources for %s; confirm with the vendor." % name_list(third))
    if shipping_rows(rows) and planned_rows(rows):
        out.append("Planned or in preview: %s." % name_list([r["product_line"] for r in planned_rows(rows)]))
    nothing = [r["product_line"] for r in rows if r["availability"] == "none-found"]
    if nothing:
        out.append("Nothing found for %s." % name_list(nothing))
    gates = unique(label(SOURCE_ACCESS, r["source_access"]).lower() for r in rows if r["source_access"] in GATED_ACCESS)
    if gates:
        out.append("Some details sit behind a %s." % " or ".join(gates))
    return " ".join(out) if out else "None recorded."


def checked_against(rows):
    pick = shipping_rows(rows) or [r for r in rows if r["availability"] != "none-found"] or rows
    types = {r["source_type"] for r in pick if r["source_url"]}
    for value in SOURCE_TYPE:
        if value in types:
            return SOURCE_TYPE[value]["label"]
    return "Web search only"


def primary_source(rows):
    for pick in (shipping_rows(rows), [r for r in rows if r["availability"] != "none-found"], rows):
        for r in pick:
            if r["source_access"] == "public" and r["source_url"]:
                return r["source_url"]
    return ""


VENDORS_COLUMNS = ["Vendor", "Category", "Status", "Available now", "Limits and what to ask", "Checked against",
                   "Source", "Post-quantum ready", "Not post-quantum ready", "Can't be upgraded", "Algorithm families",
                   "Product rows", "Gated sources", "Last checked", "Vendor page", "Vendor file"]


def vendors_csv(registry, data):
    out = []
    for slug in ordered_vendors(registry, data):
        rows = data[slug]
        families = unique(label(ALGORITHM_FAMILY, r["algorithm_family"]) for r in shipping_rows(rows)
                          if r["algorithm_family"] in ("lattice", "hash-based", "code-based", "mixed"))
        out.append({
            "Vendor": registry[slug]["vendor"],
            "Category": ", ".join(split_list(registry[slug]["category"])),
            "Status": label(STATUS, vendor_status(rows)),
            "Available now": available_now(slug, rows),
            "Limits and what to ask": limits(rows),
            "Checked against": checked_against(rows),
            "Source": primary_source(rows),
            "Post-quantum ready": str(len(ready_rows(rows))),
            "Not post-quantum ready": str(len(not_ready_rows(rows))),
            "Can't be upgraded": str(len(no_upgrade_rows(rows))),
            "Algorithm families": "; ".join(families),
            "Product rows": str(len(rows)),
            "Gated sources": str(len({r["source_url"] for r in rows if r["source_access"] in GATED_ACCESS})),
            "Last checked": max(r["checked_date"] for r in rows),
            "Vendor page": "vendors/%s.md" % slug,
            "Vendor file": "data/vendors/%s.csv" % slug,
        })
    return csv_text(VENDORS_COLUMNS, out)


def products_csv(registry, data):
    rows = []
    for slug in ordered_vendors(registry, data):
        rows.extend(data[slug])
    return csv_text(COLUMNS, rows)


# ------------------------------------------------------------- markdown

MD_SPECIAL = re.compile(r"([\\`*_\[\]<>|])")


def md(text):
    return MD_SPECIAL.sub(r"\\\1", text)


def md_link(text, url):
    target = "<%s>" % url if re.search(r"[()\s]", url) else url
    return "[%s](%s)" % (text, target)


def long_date(iso):
    day = datetime.date.fromisoformat(iso)
    return "%s %d, %d" % (day.strftime("%B"), day.day, day.year)


def display_date(value):
    """A date as people read it (May 18, 2026); a target release or quarter as written."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return long_date(value)
    if re.fullmatch(r"\d{4}-\d{2}", value):
        return datetime.date.fromisoformat(value + "-01").strftime("%B %Y")
    return value


def row_links(row, prefix=""):
    links = []
    if row["source_url"]:
        text = "Source"
        if row["source_access"] in GATED_ACCESS:
            text += ", %s" % label(SOURCE_ACCESS, row["source_access"]).lower()
        elif row["source_type"]:
            text += ", %s" % label(SOURCE_TYPE, row["source_type"]).lower()
        links.append(md_link(text, row["source_url"]))
    for column, text in (("announcement_url", "Announcement"), ("kb_url", "KB or guide")):
        if row[column] and row[column] != row["source_url"]:
            links.append(md_link(text, row[column]))
    return " · ".join(links)


BASIS_PHRASES = ("the vendor's own statement", "the vendor's end-of-life or end-of-sale notice")


def no_upgrade_line(row):
    what = label(FEATURE_AREA, row["feature_area"])
    if row["upgrade_path"] == "end-of-life":
        state = "End of life; will not get %s." % what
    elif row["availability"] == "not-supported":
        state = "Not supported, per %s." % next(
            (phrase for basis, phrase in zip(NOT_SUPPORTED_BASIS, BASIS_PHRASES) if row["notes"].startswith(basis)),
            "the vendor")
        if row["upgrade_path"] == "replace-hardware":
            state += " Newer hardware is needed."
    elif row["availability"] == "none-found":
        state = "Nothing public says this will get %s; the sources point to newer hardware." % what
    else:
        state = "%s needs this hardware; installed older hardware will not get it." % what
    parts = ["**%s**:" % md(product_name(row)), md(state), md(row["customer_action"])]
    if row["claim_check"]:
        parts.append("Claim check: " + md(row["claim_check"]))
    links = row_links(row)
    return "- " + " ".join(parts) + (" " + links if links else "")


# How a row's facts read on a vendor page; n/a facts are left out.
PHRASES = {
    "default_state": {"on": "On by default", "opt-in": "Opt-in: has to be turned on", "unknown": "Default not stated"},
    "fips_interaction": {"compatible": "Works in FIPS mode", "not-in-fips-mode": "Off in FIPS mode",
                         "pending-validation": "Waiting on FIPS validation", "unknown": "FIPS behavior not stated"},
    "hybrid": {"yes": "Hybrid with a classical algorithm", "no": "PQC only, no classical algorithm",
               "unknown": "Hybrid not stated"},
    "pqc_key_exchange": {"yes": "Key exchange: post-quantum ready", "no": "Key exchange: not post-quantum ready",
                         "non-standard-pqc": "Key exchange: post-quantum, but not ML-KEM",
                         "unknown": "Key exchange not stated"},
    "implementation": {"hardware": "Runs in hardware", "software": "Runs in software"},
}


def claim_line(row, indent="  "):
    return indent + "**Claim check:** " + md(row["claim_check"]) if row["claim_check"] else ""


def feature_line(row):
    head = label(FEATURE_AREA, row["feature_area"])
    if algorithm_text(row):
        head += " · " + algorithm_text(row)
    facts = []
    if models(row):
        facts.append("Models: " + models(row))
    if row["min_version"]:
        facts.append("From " + row["min_version"])
    if row["availability"] in ("preview", "announced"):
        facts.append(label(AVAILABILITY, row["availability"])
                     + (" (%s)" % display_date(row["announced_date"]) if row["announced_date"] else ""))
    if row["feature_area"] != "crypto-inventory":
        facts += [PHRASES[c][row[c]] for c in PHRASES if row[c] in PHRASES[c]]
    path = row["upgrade_path"]
    facts.append("How to get it: " + ("not stated" if path == "unknown" else label(UPGRADE_PATH, path).lower()))
    lines = ["- **%s**. %s." % (md(head), md(". ".join(facts)))]
    lines.append("  What to do: " + md(row["customer_action"]))
    if row["claim_check"]:
        lines.append(claim_line(row))
    if row["algorithms"] and row["algorithms"] != algorithm_text(row):
        lines.append("  Vendor's wording: " + md(row["algorithms"]))
    if row["notes"]:
        lines.append("  Notes: " + md(row["notes"]))
    links = row_links(row)
    if links:
        lines.append("  " + links)
    return "\n".join(lines)


def grouped(rows, render):
    out = []
    by_line = OrderedDict()
    for r in rows:
        by_line.setdefault(r["product_line"], []).append(r)
    for product_line, group in by_line.items():
        out += ["### " + md(product_line), ""]
        out += [render(r) for r in group]
        out.append("")
    return out


def nothing_line(row):
    text = "- **%s**" % md(product_name(row))
    if row["notes"]:
        text += ": " + md(row["notes"])
    if row["pqc_key_exchange"] == "no":
        text += " Key exchange: not post-quantum ready."
    if row["claim_check"]:
        text += " Claim check: " + md(row["claim_check"])
    links = row_links(row)
    return text + (" " + links if links else "")


def vendor_page(slug, entry, rows, has_parts=False):
    status = vendor_status(rows)
    out = ["# " + md(entry["vendor"]), "",
           "**%s.** %s." % (STATUS[status]["label"], md(STATUS[status]["meaning"].rstrip("."))), "",
           "Category: %s." % md(", ".join(split_list(entry["category"])))]
    if entry["scope"]:
        out[-1] += " Scope: " + md(entry["scope"])
    out += ["", "Last checked %s. Vendors change PQC support often, so the vendor's own documentation wins "
            "over this page. Generated from [data/vendors/%s.csv](../data/vendors/%s.csv); questions still open "
            "for the vendor are in [GAPS.md](../GAPS.md)." % (long_date(max(r["checked_date"] for r in rows)), slug, slug), ""]
    if has_parts:
        out += ["Checking a specific model or part number? See [%s part numbers](%s-part-numbers.md)."
                % (md(entry["vendor"]), slug), ""]
    sections = [
        ("Available now", shipping_rows(rows), feature_line),
        ("Planned or in preview", planned_rows(rows), feature_line),
    ]
    for title, picked, render in sections:
        if picked:
            out += ["## " + title, ""] + grouped(picked, render)
    blocked = no_upgrade_rows(rows)
    if blocked:
        out += ["## Can't be upgraded", ""] + [no_upgrade_line(r) for r in blocked] + [""]
    if detection_rows(rows):
        out += ["## Detection tooling", "",
                "These find where older cryptography is in use. They do not add PQC protection.", ""]
        out += grouped(detection_rows(rows), feature_line)
    nothing = [r for r in rows if r["availability"] == "none-found" and r not in blocked]
    if nothing:
        out += ["## Nothing found", "",
                "No public PQC statement was found for these vendors. That does not mean the vendor has no plan.", ""]
        out += [nothing_line(r) for r in nothing] + [""]
    return "\n".join(out)


def vendor_pages(registry, data, with_parts=()):
    return OrderedDict((PAGES_DIR / (slug + ".md"), vendor_page(slug, registry[slug], data[slug], slug in with_parts))
                       for slug in sorted(data))


# ----------------------------------------------------------- part numbers
#
# Three layers per vendor answer "can this exact part number get PQC?":
#   data/catalog/<slug>.csv    models and orderable part numbers, with end-of-sale and end-of-support dates
#   data/releases/<slug>.csv   which software releases each model can run
#   data/vendors/<slug>.csv    which release adds which PQC feature (the product rows above)
# build joins them into part-numbers.csv and one vendors/<slug>-part-numbers.md page per vendor.

CATALOG_DIR = ROOT / "data" / "catalog"
RELEASES_DIR = ROOT / "data" / "releases"
PARTS_CSV = ROOT / "part-numbers.csv"

CATALOG_COLUMNS = [
    "vendor", "product_line", "model_family", "model", "model_name", "aliases", "part_number", "kind",
    "hardware_generation", "description", "end_of_sale", "end_of_support", "replacement",
    "lifecycle_url", "lifecycle_access", "source_url", "source_access", "checked_date", "notes",
]
CATALOG_REQUIRED = ("product_line", "model", "part_number", "kind", "source_url", "source_access", "checked_date")
RELEASE_COLUMNS = [
    "vendor", "product_line", "software", "model", "branch", "build", "basis", "first_release", "last_release",
    "releases", "source_url", "source_access", "checked_date", "notes",
]
RELEASE_REQUIRED = ("product_line", "software", "model", "branch", "build", "basis", "first_release",
                    "last_release", "source_url", "source_access", "checked_date")
RELEASE_BUILD = vocab(
    ("general", "General release", "The release's own supported-model list names the model."),
    ("special", "Special build", "The vendor lists the model apart from the general releases, for a special build "
                                 "of the release, such as one made for new hardware."),
)

RELEASE_BASIS = vocab(
    ("list", "Listed", "A vendor page names the model for each release, or for the branch, that the row covers: "
                       "a supported-model list, a hardware table, or a lifecycle page that names the last release."),
    ("minimum", "Minimum only", "A vendor page gives only the model's minimum release, such as a data sheet's. The "
                                "row is a floor, not the model's last release: it never answers replace, and an "
                                "update that rests on it says it is inferred."),
    ("inferred", "Inferred", "The releases are inferred from what a page does say: a first release and no "
                             "discontinuation, a range or a minimum and maximum, release notes that cover a whole "
                             "series or family, or a guide's software options. Answers quote the row's notes."),
)
# A note that gives only a range, a minimum or a first release reads as one of those, not as a list.
BASIS_WORDING = re.compile(r"\bas the minimum\b|\bwith a minimum of\b|\bmaximum\b|\bsupported beginning in\b|"
                           r"\bno longer supported from\b|\bsoftware options\b", re.I)

PART_KIND = vocab(
    ("hardware", "Hardware", "The appliance's own orderable part number, including regional, power, high-availability "
                             "and other variants the vendor sells under their own number."),
    ("bundle", "Bundle", "One orderable part number for the appliance together with support or security services "
                         "for a term."),
    ("revision", "Hardware revision", "A part number on the unit's label that marks a hardware revision, when the "
                                      "vendor ties releases to it."),
    ("model", "Model only", "A model the vendor names in a supported-models list or lifecycle page, with no orderable "
                            "part number found in a public source. The model code stands in for the part number."),
)
PART_ANSWER = vocab(
    ("update", "Update", "A release this model runs adds an ML-KEM key exchange. The Why column in part-numbers.csv says "
                         "what shows that the model runs it: a vendor list that names the model for each release, a vendor page quoted "
                         "in its own words, or, where it starts \"Inferred:\", a minimum release the vendor states. "
                         "Most such features are opt-in, so turn them on after the update."),
    ("replace", "Replace", "The model's newest release is older than the vendor's first release with an ML-KEM key "
                           "exchange, or a vendor page, quoted in the Why column, puts the model or its product line at end "
                           "of life or says it needs new hardware; the models that page covers are this "
                           "repository's reading of it."),
    ("unknown", "Unknown", "No general release list here names this model, the vendor names only other models for "
                           "its ML-KEM key exchange, or the vendor has not released one for this product line."),
)
PARTS_COLUMNS = [
    "Vendor", "Part number", "Kind", "Model", "Model name", "Model family", "Product line", "Answer", "Why",
    "What to do", "PQC release", "PQC feature", "Newest release", "Other PQC features", "Limits",
    "End of sale", "End of support", "Lifecycle access", "Catalog source", "Release source", "PQC source",
    "Lifecycle source",
]
LIFECYCLE_RANGE = (datetime.date(1990, 1, 1), datetime.date(2100, 12, 31))
RELEASE_START = re.compile(r"^\d")


def part_key(text):
    """A part number or model with case, spaces and punctuation folded away: fg 60f, FG-60F and FG_60F match."""
    return re.sub(r"[^A-Z0-9]", "", (text or "").upper())


def version_key(text):
    """The numbers in a release name, to order releases of one product: 7.6.10 after 7.6.9, 10.2.4-h3 after 10.2.4.
    A hotfix the release needs ("R82 with Jumbo Hotfix Take 41") is not part of the release."""
    return tuple(int(n) for n in re.findall(r"\d+", HOTFIX_RE.sub("", text or "")))


# A hotfix written after a first release: "R82 with Jumbo Hotfix Take 41".
HOTFIX_RE = re.compile(r"\s+with\s+jumbo hotfix.*$", re.I)

# Release names a vendor uses for the numbers in its release files: Check Point's Gaia 82.0 is R82.
RELEASE_NAMES = {
    "Gaia": lambda v: re.sub(r"^(\d+)\.(\d+)$", lambda m: "R" + m.group(1) + ("" if m.group(2) == "0" else
                                                                                "." + m.group(2)), v),
}


def in_branch(release, branch):
    """True when release belongs to branch: 7.6.10 is in 7.6, 7.60.1 is not."""
    return release == branch or (release.startswith(branch) and not release[len(branch)].isdigit())


def check_lifecycle_date(where, column, value, problems):
    if not value:
        return
    if not DATE_RE.match(value):
        problems.add(where, "%s %r: use YYYY-MM-DD" % (column, value))
        return
    try:
        day = datetime.date.fromisoformat(value)
    except ValueError:
        problems.add(where, "%s %r is not a real date" % (column, value))
        return
    if not LIFECYCLE_RANGE[0] <= day <= LIFECYCLE_RANGE[1]:
        problems.add(where, "%s %s is out of range" % (column, value))


def check_source(where, row, problems, url_column="source_url", access_column="source_access", what="source"):
    url, access = row[url_column], row[access_column]
    if url and not URL_RE.match(url):
        problems.add(where, "%s %r is not one http(s) URL" % (url_column, url))
    if access and access not in SOURCE_ACCESS:
        problems.add(where, "%s %r: use one of %s" % (access_column, access, ", ".join(SOURCE_ACCESS)))
    if access == "none-found" and url:
        problems.add(where, "%s none-found needs an empty %s" % (access_column, url_column))
    if access and access != "none-found" and not url:
        problems.add(where, "%s %s needs a %s (for a gated %s, the gate's URL)" % (access_column, access, url_column, what))


def validate_catalog_row(where, row, vendor_name, problems):
    for column in CATALOG_COLUMNS:
        if column not in ("source_url", "lifecycle_url"):
            check_text(where, column, row[column], problems)
    if row["vendor"] != vendor_name:
        problems.add(where, "vendor %r must match data/registry.csv (%r)" % (row["vendor"], vendor_name))
    for column in CATALOG_REQUIRED:
        if not row[column]:
            problems.add(where, "%s is required" % column)
    if row["kind"] and row["kind"] not in PART_KIND:
        problems.add(where, "kind %r: use one of %s" % (row["kind"], ", ".join(PART_KIND)))
    check_source(where, row, problems)
    if row["source_access"] and row["source_access"] != "public":
        problems.add(where, "a catalog row needs a public source; a part number seen only behind a login stays out")
    if row["checked_date"]:
        check_date(where, "checked_date", row["checked_date"], problems)
    if row["kind"] == "model" and part_key(row["part_number"]) != part_key(row["model"]):
        problems.add(where, "a model-only row repeats its model in part_number")
    if row["aliases"] and row["aliases"] != "; ".join(split_list(row["aliases"])):
        problems.add(where, "aliases: separate names with '; '")
    for column in ("end_of_sale", "end_of_support"):
        check_lifecycle_date(where, column, row[column], problems)
    if row["end_of_sale"] and row["end_of_support"] and row["end_of_support"] < row["end_of_sale"]:
        problems.add(where, "end_of_support is before end_of_sale")
    check_source(where, row, problems, "lifecycle_url", "lifecycle_access", "lifecycle source")
    if row["lifecycle_url"] and not row["lifecycle_access"]:
        problems.add(where, "lifecycle_url needs lifecycle_access")
    if (row["end_of_sale"] or row["end_of_support"] or row["replacement"]) and row["lifecycle_access"] != "public":
        problems.add(where, "end-of-sale, end-of-support and replacement need a public lifecycle source; when the "
                            "dates sit behind a login, leave them empty and record the gate in lifecycle_url and "
                            "lifecycle_access")


def validate_release_row(where, row, vendor_name, problems):
    for column in RELEASE_COLUMNS:
        if column != "source_url":
            check_text(where, column, row[column], problems)
    if row["vendor"] != vendor_name:
        problems.add(where, "vendor %r must match data/registry.csv (%r)" % (row["vendor"], vendor_name))
    for column in RELEASE_REQUIRED:
        if not row[column]:
            problems.add(where, "%s is required" % column)
    check_source(where, row, problems)
    if row["source_access"] and row["source_access"] != "public":
        problems.add(where, "a release row needs a public source; record a gated matrix in GAPS through the vendor "
                            "file instead")
    if row["checked_date"]:
        check_date(where, "checked_date", row["checked_date"], problems)
    branch = row["branch"]
    if branch and (not RELEASE_START.match(branch) or len(version_key(branch)) < 2):
        problems.add(where, "branch %r: write the release train as two numbers, such as 7.6 or 17.12" % branch)
    for column in ("first_release", "last_release"):
        value = row[column]
        if value and branch and (not RELEASE_START.match(value) or not in_branch(value, branch)):
            problems.add(where, "%s %r is not a release in branch %r" % (column, value, branch))
    if row["first_release"] and row["last_release"] and \
            version_key(row["first_release"]) > version_key(row["last_release"]):
        problems.add(where, "first_release is after last_release")
    if row["build"] and row["build"] not in RELEASE_BUILD:
        problems.add(where, "build %r: use one of %s" % (row["build"], ", ".join(RELEASE_BUILD)))
    if row["basis"] and row["basis"] not in RELEASE_BASIS:
        problems.add(where, "basis %r: use one of %s" % (row["basis"], ", ".join(RELEASE_BASIS)))
    elif row["basis"] == "list" and BASIS_WORDING.search(row["notes"]):
        problems.add(where, "basis list, but the notes give a minimum, a range or a first release (%r); use minimum "
                            "or inferred" % BASIS_WORDING.search(row["notes"]).group(0))
    if row["releases"]:
        listed = split_list(row["releases"])
        if row["releases"] != "; ".join(listed):
            problems.add(where, "releases: separate them with '; '")
        bad = [r for r in listed if branch and (not RELEASE_START.match(r) or not in_branch(r, branch))]
        if bad:
            problems.add(where, "releases %s are not in branch %r" % (", ".join(bad), branch))
        elif listed != sorted(unique(listed), key=version_key):
            problems.add(where, "releases: list each release once, oldest first")
        elif (listed[0], listed[-1]) != (row["first_release"], row["last_release"]):
            problems.add(where, "releases must start at first_release and end at last_release")


def load_layer(directory, columns, registry, problems, validate):
    out = OrderedDict()
    if not directory.exists():
        return out
    for path in sorted(directory.glob("*")):
        where = rel(path)
        if path.suffix != ".csv":
            problems.add(where, "files here end in .csv")
            continue
        if path.stem not in registry:
            problems.add(where, "slug %r is not in data/registry.csv" % path.stem)
            continue
        text, header, raw = read_csv(path)
        if header != columns:
            problems.add(where, "header must be: " + ",".join(columns))
            continue
        rows = []
        for line_no, values in raw:
            loc = "%s:%d" % (where, line_no)
            if len(values) != len(columns):
                problems.add(loc, "expected %d values, found %d" % (len(columns), len(values)))
                continue
            row = OrderedDict(zip(columns, values))
            for column, value in row.items():
                if value != value.strip():
                    problems.add(loc, "%s has leading or trailing spaces" % column)
            validate(loc, row, registry[path.stem]["vendor"], problems)
            row["_where"] = loc
            rows.append(row)
        if not rows:
            problems.add(where, "no rows")
        if len(rows) == len(raw) and text != csv_text(columns, rows):
            problems.add(where, "not in canonical CSV form; run: python3 tools/build.py fmt")
        out[path.stem] = rows
    return out


AGREE_BY_MODEL = ("product_line", "model_family", "model_name", "hardware_generation", "end_of_sale",
                  "end_of_support", "replacement")


def load_parts(registry, data, problems):
    """The catalog and release layers, checked against each other and against the vendor files."""
    catalog = load_layer(CATALOG_DIR, CATALOG_COLUMNS, registry, problems, validate_catalog_row)
    releases = load_layer(RELEASES_DIR, RELEASE_COLUMNS, registry, problems, validate_release_row)
    for slug, rows in catalog.items():
        seen = {}
        for row in rows:
            key = part_key(row["part_number"])
            if key in seen:
                problems.add(row["_where"], "part number %r repeats %s" % (row["part_number"], seen[key]))
            seen.setdefault(key, row["_where"])
        by_model = OrderedDict()
        for row in rows:
            by_model.setdefault(row["model"], []).append(row)
        for model, group in by_model.items():
            for column in AGREE_BY_MODEL:
                values = unique(r[column] for r in group)
                if len(values) > 1:
                    problems.add(group[0]["_where"], "model %s has different %s values: %s"
                                 % (model, column, "; ".join(values)))
    for slug, rows in releases.items():
        if slug not in catalog:
            problems.add(rel(RELEASES_DIR / (slug + ".csv")), "needs data/catalog/%s.csv for its models" % slug)
            continue
        models = {r["model"] for r in catalog[slug]}
        lines = {r["product_line"] for r in data.get(slug, [])}
        seen = {}
        for row in rows:
            if row["model"] not in models:
                problems.add(row["_where"], "model %r is not in data/catalog/%s.csv" % (row["model"], slug))
            if row["product_line"] not in lines:
                problems.add(row["_where"], "product_line %r matches no product_line in data/vendors/%s.csv; it "
                                            "names the product rows whose features these releases carry"
                             % (row["product_line"], slug))
            key = (row["model"], row["software"], row["branch"], row["build"])
            if key in seen:
                problems.add(row["_where"], "repeats %s" % seen[key])
            seen.setdefault(key, row["_where"])
    return catalog, releases


def model_keys(rows):
    """Every way the catalog writes a model, folded by part_key, mapped to the model."""
    keys = {}
    for row in rows:
        for name in [row["model"], row["model_name"]] + split_list(row["aliases"]):
            if part_key(name):
                keys.setdefault(part_key(name), row["model"])
    return keys


def named_models(row, keys, all_models):
    """The catalog models a product row names in model_or_series or part_number. 'and variants' adds the
    models whose code extends a named one (FG-40F-3G4G for FG-40F)."""
    text = row["model_or_series"] + "; " + row["part_number"]
    found, word = set(), ""
    for token in re.split(r"[,;/()]|\band\b", text):
        model = keys.get(part_key(token))
        bare = re.match(r"\s*(\d+[A-Z]+)\b", token)
        if not model and bare and word:
            # "FortiGate 40F, 60F and 50G series": 60F and 50G take the product word of 40F.
            model = keys.get(part_key(word + bare.group(1)))
        if model:
            found.add(model)
            named = re.match(r"\s*([A-Za-z][A-Za-z ]*?)\s*\d", token)
            word = named.group(1) if named else word
    if found and re.search(r"\bvariants?\b", text, re.I):
        for model in all_models:
            if any(model.startswith(base + "-") for base in found):
                found.add(model)
    return found


def reach(min_version, rel_row):
    """The release at which a model on rel_row gets a feature that starts at min_version, or None.
    A feature is taken to stay in every later branch; a product row that names a model records an exception.
    With releases listed, only those count: a release whose list leaves the model out is skipped."""
    need, branch = version_key(min_version), version_key(rel_row["branch"])[:2]
    if len(need) == 1:
        need += (0,)  # R82 is 82.0
    if not need or len(branch) < 2:
        return None
    first = rel_row["first_release"] or rel_row["branch"]
    if branch > need[:2]:
        return first
    if branch == need[:2] and version_key(rel_row["last_release"]) >= need:
        listed = split_list(rel_row["releases"])
        if listed:
            return min((r for r in listed if version_key(r) >= need), key=version_key)
        return first if version_key(first) > need else min_version
    return None


def first_sentence(text):
    m = re.match(r"(.+?[.;])(\s|$)", text)
    return (m.group(1) if m else text).rstrip(";.") + "."


def lifecycle_text(row):
    if row["lifecycle_access"] in GATED_ACCESS:
        return "%s: %s" % (label(SOURCE_ACCESS, row["lifecycle_access"]), row["lifecycle_url"])
    return ""


def reached_features(features, rows):
    """(release, feature row, release row) for each feature a model gets on these release rows, earliest first."""
    found = []
    for i, f in enumerate(features):
        options = [(reach(f["min_version"], r), r) for r in rows if r["product_line"] == f["product_line"]]
        options = [(v, r) for v, r in options if v]
        if options:
            version, rel_row = min(options, key=lambda o: version_key(o[0]))
            found.append((version, f, rel_row, f.get("_pos", i)))
    # At the same release, feature areas keep the vendor file's order; within one area, a row that names the
    # model comes before a general row.
    first = {}
    for _, f, _, pos in found:
        first[f["feature_area"]] = min(pos, first.get(f["feature_area"], pos))
    found.sort(key=lambda x: (version_key(x[0]), first[x[1]["feature_area"]], 0 if x[1].get("_named") else 1, x[3]))
    return [x[:3] for x in found]


def scope_text(row):
    """An ML-KEM row for data at rest runs inside the drive, not on the wire: say so wherever it decides an answer."""
    if not row or row["feature_area"] != "data-at-rest" or row["pqc_key_exchange"] != "yes":
        return ""
    where = row["hardware_generation"].split(";")[0].strip() or "drives"
    return ("Scope: the ML-KEM is only inside the %s, for the drive's key hand-off and firmware checks; it does not "
            "change host-to-array or management encryption." % where)


def lifecycle_release(software, release, rel_row, current, vendor_name=""):
    """What a lifecycle page says of a model's release: the last one, when the product line has a newer branch
    the model is not on, or else only the newest one it lists."""
    newest_branch = (current or {}).get((rel_row["product_line"], rel_row["software"]), ("",))[0]
    if newest_branch and version_key(rel_row["branch"]) < version_key(newest_branch):
        return "names %s as the last release for this model" % release_name(software, release, vendor_name), True
    return "lists %s as the newest release for this model" % release_name(software, release, vendor_name), False


def release_name(software, version, vendor_name=""):
    """A release as an answer prints it: the software's name, then the version. A version that already starts
    with the software's name, with or without the vendor's name in front ("EOS 4.35.1F" for EOS, "IOS XE 26.1"
    for Cisco IOS XE), prints as it is."""
    if software in RELEASE_NAMES:
        return RELEASE_NAMES[software](bare_release(software, version, vendor_name))
    last = software.split(" ")[-1] if software else ""
    if last and version.lower().startswith(last.lower() + " "):
        # "Firmware 13.8.0" on nShield Firmware prints once: nShield Firmware 13.8.0.
        return "%s %s" % (software, version[len(last) + 1:])
    first = re.match(r"([A-Z][A-Za-z]{2,}) \d", version)
    if first and first.group(1).lower() not in software.lower().split():
        # "Firmware 13.8.0" on nShield Connect Image is a firmware release, not an image: it prints as it is.
        return version
    if not software or bare_release(software, version, vendor_name) != version or (
            version.lower() in [n.lower() for n in software_names(software, vendor_name)]):
        return version
    return "%s %s" % (software, version)


def software_names(software, vendor_name=""):
    """The software's name, and the same without the vendor's name in front (IOS XE for Cisco IOS XE)."""
    names = [software] if software else []
    first = vendor_name.split(" ")[0]
    if first and software.lower().startswith(first.lower() + " "):
        names.append(software[len(first) + 1:])
    return names


def bare_release(software, version, vendor_name=""):
    """A version without the software's name in front, for columns that print only versions."""
    for name in software_names(software, vendor_name):
        if version.lower().startswith(name.lower() + " "):
            return version[len(name) + 1:]
    return version


def minimum_row(rel_row):
    """A release row whose basis is a minimum release only, such as a data sheet's: the model runs that release
    and later, so the row is a floor, not the model's last release."""
    return bool(rel_row) and rel_row["basis"] == "minimum"


def quoted_row(rel_row):
    """A release row with no list that names the model for each release. An answer that rests on it quotes the
    row's notes rather than saying a list names the model."""
    return bool(rel_row) and rel_row["basis"] in ("minimum", "inferred")


def page_statement(row):
    """A vendor-file row's account of its page: the notes' first sentence after the Basis sentence, which
    quotes or states what the page says."""
    text = re.sub(r"^Basis:[^.]*\.\s*", "", row["notes"].strip())
    return lead_sentence(text) if text else row["product_line"]


def lead_sentence(text):
    """The first sentence of text, without its full stop; a quotation inside it does not end it."""
    quoted, end = False, len(text)
    for i, ch in enumerate(text):
        before, after = text[i - 1] if i else " ", text[i + 1] if i + 1 < len(text) else " "
        if ch in "'\"\u2018\u201c" and not quoted and (before.isspace() or before in "(:") and not after.isspace():
            quoted = True
        elif ch in "'\"\u2019\u201d" and quoted and (after.isspace() or after in ".,;:)"):
            quoted = False
            if before in ".!?" and after.isspace():
                end = i + 1  # 'A quoted sentence.' ends the sentence too
                break
        elif ch in ".;!?" and not quoted and after.isspace():
            end = i + 1
            break
    return text[:end].rstrip(";").rstrip(".")


def own_release_action(action, min_version, version):
    """The vendor's action with this model's first release in place of the feature's: a model that first runs the
    feature at 4.36.2F is not told to "Upgrade EOS to 4.35.1F or later". True when the action changed."""
    floor = DOTTED_RELEASE_WORD.search(min_version or "")
    need = DOTTED_RELEASE_WORD.search(version or "")
    if not floor or not need:
        return action, False
    low, high = version_key(floor.group(0)), version_key(need.group(0))
    width = max(len(low), len(high))
    if high + (0,) * (width - len(high)) <= low + (0,) * (width - len(low)):
        return action, False  # 11.2.0 is 11.2
    floor, need = floor.group(0), need.group(0)
    spot = re.compile(r"(?<![\d.])%s(?= or later)" % re.escape(floor))
    if len(spot.findall(action)) != 1:
        return action, False
    # "Upgrade the firewall and its IKEv2 peer to PAN-OS 11.2 or later": the peer still needs only the feature's
    # first release, so the model's own release goes on the device alone.
    both = re.compile(r"\b(the [\w-]+) and its ([\w -]+?) to ((?:[\w-]+ )*?)%s(?= or later)" % re.escape(floor))
    if both.search(action):
        return both.sub(lambda m: "%s to %s%s or later and its %s to %s%s" % (
            m.group(1), m.group(3), need, m.group(2), m.group(3), floor), action), True
    return spot.sub(need, action), True


# A dotted release with any letter suffix or hotfix, such as 4.35.1F or 12.1.4-h2.
DOTTED_RELEASE_WORD = re.compile(r"\d+(?:\.\d+)+[A-Za-z]*(?:-h\d+)?")


def full_sentence(text):
    """text with one full stop: none is added after a sentence that already ends, inside a quotation or not."""
    return text if re.search(r"[.!?]['\"\u2019\u201d]?$", text) else text + "."


def note_text(rel_row):
    return rel_row["notes"].strip().rstrip(".") + "."


def answer_part(part, rels, features, limits, vendor_name, planned=(), kem_all=(), current=None, eol=(), tops=None,
                unstated=(), stated=()):
    """One row of part-numbers.csv. General releases decide the answer; special builds count only for a
    model that has no general release, and are mentioned when they add the feature earlier. current maps each
    product line and software to the newest branch any model runs on a general release, and that branch's
    newest list. eol holds vendor-file rows, from the vendor's own public pages, that mark this model or its
    product line not supported and end of life or needing new hardware. stated holds generally available
    vendor-file rows that state a PQC key exchange for this model or its product line, with or without a
    release; an answer with no release rows says what they state."""
    out = OrderedDict((c, "") for c in PARTS_COLUMNS)
    out.update({"Vendor": vendor_name, "Part number": part["part_number"], "Kind": label(PART_KIND, part["kind"]),
                "Model": part["model"], "Model name": part["model_name"], "Model family": part["model_family"],
                "Product line": part["product_line"], "End of sale": part["end_of_sale"],
                "End of support": part["end_of_support"],
                "Lifecycle access": label(SOURCE_ACCESS, part["lifecycle_access"]) if part["lifecycle_access"] else "",
                "Catalog source": part["source_url"], "Lifecycle source": part["lifecycle_url"]})
    general = [r for r in rels if r["build"] == "general"]
    special = [r for r in rels if r["build"] == "special"]
    newest = max(general or special, key=lambda r: version_key(r["last_release"])) if rels else None
    # A model can run more than one software line (FortiAP and FortiAP-W2): name the line of the row in hand.
    software = newest["software"] if newest else ""

    def rn(version, sw=None):
        return release_name(software if sw is None else sw, version, vendor_name)

    lines = {r["product_line"] for r in rels}
    features = [f for f in features if f["product_line"] in lines]
    shown_newest = [r for r in (general or special) if not minimum_row(r)]
    if shown_newest:
        # A minimum release is a floor, not a release the vendor lists for the model: print none.
        top = max(shown_newest, key=lambda r: version_key(r["last_release"]))
        out["Newest release"] = release_name(top["software"], top["last_release"], vendor_name) + (
            "" if general else " (special build)")
    reached, reached_special = reached_features(features, general), reached_features(features, special)
    shown = reached or reached_special
    if shown:
        firsts = OrderedDict()
        for version, f, rel_row in shown:
            area = f["feature_area"]
            firsts.setdefault(label(FEATURE_AREA, area) + (" (see the vendor page)" if area == "other" else ""),
                              bare_release(rel_row["software"], version, vendor_name))
        out["Other PQC features"] = "; ".join("%s from %s" % (area, v) for area, v in firsts.items())
    out["Limits"] = " ".join(unique("%s from %s: %s" % (label(FEATURE_AREA, r["feature_area"]),
                                                       bare_release(software, r["min_version"], vendor_name),
                                                       first_sentence(r["customer_action"]))
                                    for r in limits if any(reach(r["min_version"], x) for x in rels)))
    kem = [x for x in reached if x[1]["pqc_key_exchange"] == "yes"]
    kem_special = [x for x in reached_special if x[1]["pqc_key_exchange"] == "yes"]
    if kem or kem_special:
        version, f, rel_row = (kem or kem_special)[0]
        software = rel_row["software"]
        out["_feature"] = f
        area = label(FEATURE_AREA, f["feature_area"])
        state = {"opt-in": " It is opt-in: turn it on after the update.", "on": " It is on by default."}
        out.update({"Answer": "update",
                    "PQC release": rn(version, software) + ("" if kem else " (special build)"),
                    "PQC feature": "%s (%s)" % (area, algorithm_text(f) or f["algorithms"]),
                    "Release source": rel_row["source_url"], "PQC source": f["source_url"]})
        if not kem:
            why = ("%s added an ML-KEM key exchange for %s. No general release lists this model; the "
                   "vendor lists it for a special build of %s." % (rn(f["min_version"], software), area,
                                                                  rn(version, software)))
            prefix = "This model runs only a special build of %s or later so far. " % rn(version, software)
        elif minimum_row(rel_row):
            # Only a minimum release is public: the model is taken to run the ML-KEM release.
            why = ("Inferred: %s publishes no public list of the models each %s release runs. %s %s an ML-KEM key "
                   "exchange for %s. %s" % (vendor_name, software_names(software, vendor_name)[-1],
                                            rn(f["min_version"], software),
                                            "adds" if version == f["min_version"] else "added", area,
                                            note_text(rel_row)))
            prefix = "" if version == f["min_version"] else "This model needs %s or later. " % rn(version, software)
            out["_basis"] = "minimum"
        elif rel_row["source_url"] == part["lifecycle_url"] and not quoted_row(rel_row):
            # The vendor's lifecycle page, not a supported-model list, names the release for this model.
            text, last = lifecycle_release(software, rel_row["last_release"], rel_row, current, vendor_name)
            why = ("%s %s an ML-KEM key exchange for %s, and the %s lifecycle page %s (%s)." % (
                rn(f["min_version"], software), "adds" if version == f["min_version"] else "added", area,
                vendor_name, text, rel_row["source_url"]))
            prefix = "%s is the last release for this model. " % rn(version, software) if last else (
                "" if version == f["min_version"] else "This model needs %s or later. " % rn(version, software))
        elif quoted_row(rel_row):
            # No list names the model for each release: say what the source shows, in the row's own words.
            why = "%s %s an ML-KEM key exchange for %s. %s" % (
                rn(f["min_version"], software), "adds" if version == f["min_version"] else "added", area,
                note_text(rel_row))
            prefix = "" if version == f["min_version"] else "This model needs %s or later. " % rn(version, software)
        elif version == f["min_version"]:
            why = "%s adds an ML-KEM key exchange for %s, and its supported-model list names this model." % (
                rn(version, software), area)
            prefix = ""
        else:
            why = ("%s added an ML-KEM key exchange for %s; the first release with it whose supported-model "
                   "list names this model is %s." % (rn(f["min_version"], software), area, rn(version, software)))
            prefix = "This model needs %s or later. " % rn(version, software)
        if kem and kem_special and version_key(kem_special[0][0]) < version_key(version):
            why += " The vendor also lists this model for a special build of %s." % rn(
                kem_special[0][0], kem_special[0][2]["software"])
        if scope_text(f):
            # The ML-KEM is in the drives, not in the release: the release is the first that takes them.
            where = f["hardware_generation"].split(";")[0].strip() or "drives"
            why = re.sub(r"^%s (adds|added) an ML-KEM key exchange for [^.;]*" % re.escape(rn(f["min_version"], software)),
                         "%s is the first release that supports the %s, which carry an ML-KEM key exchange inside the "
                         "drive" % (rn(f["min_version"], software), where), why)
        out["Why"] = why + state.get(f["default_state"], "")
        if f["fips_interaction"] == "not-in-fips-mode":
            out["Why"] += " It is off while FIPS mode is on."
        if kem and newest is not rel_row and newest["source_url"] == part["lifecycle_url"]:
            if not quoted_row(newest):
                out["Why"] += " The %s lifecycle page %s (%s)." % (
                    vendor_name, lifecycle_release(newest["software"], newest["last_release"], newest, current,
                                                   vendor_name)[0], newest["source_url"])
            elif note_text(newest) not in out["Why"]:
                out["Why"] += " " + note_text(newest)
        action, own = own_release_action(f["customer_action"], f["min_version"], version)
        out["What to do"] = ("" if own and prefix.startswith("This model needs") else prefix) + action
        if part["end_of_support"] and part["end_of_support"] < part["checked_date"]:
            out["Why"] += " Its end of support, %s, had passed when its catalog row was checked on %s." % (
                part["end_of_support"], part["checked_date"])
            out["What to do"] = ("The vendor's support for this model ended on %s; plan its replacement. " %
                                 part["end_of_support"]) + out["What to do"]
        out["Limits"] = " ".join(x for x in (scope_text(f), out["Limits"]) if x)
        return out
    kem_lines = [f for f in kem_all if f["product_line"] in lines] or [
        f for f in features if f["pqc_key_exchange"] == "yes"]
    first = min(kem_lines, key=lambda f: version_key(f["min_version"])) if kem_lines else None
    # Replace compares within each product line that has an ML-KEM row: the model's newest release on that line
    # against the line's first ML-KEM release. It needs release data for the line that reaches that release, so
    # a feature newer than the release files never cuts a model off; validate reports that gap. A data sheet's
    # minimum release is a floor, not the model's last release, and never answers replace.
    # A row with a min_version is a statement about hardware only for a model it names that already runs that
    # release; otherwise the release rows decide.
    eol = [r for r in eol if not r["min_version"] or (
        r.get("_named") and any(reach(r["min_version"], x) for x in general if x["product_line"] == r["product_line"]))]
    eol = [r for r in eol if r["product_line"] in lines | {part["product_line"]}] or [
        r for r in eol if r.get("_named")]
    eol.sort(key=lambda r: not r.get("_named"))  # a row that names this model before one for its whole line
    cut_off = []
    for line in unique(f["product_line"] for f in kem_lines):
        on_line = [r for r in general if r["product_line"] == line]
        first_on = min((f for f in kem_lines if f["product_line"] == line), key=lambda f: version_key(f["min_version"]))
        top = (tops or {}).get(line, "")
        if not on_line or not top or version_key(top) < version_key(first_on["min_version"]):
            cut_off = []
            break
        mine = max(on_line, key=lambda r: version_key(r["last_release"]))
        if minimum_row(mine) or version_key(mine["last_release"]) >= version_key(first_on["min_version"]):
            cut_off = []
            break
        cut_off.append((mine, first_on))
    if cut_off and not any(r.get("_named") for r in eol):
        # A vendor page about this very model, such as its end-of-life notice, speaks before the release lists.
        newest, first = min(cut_off, key=lambda x: version_key(x[1]["min_version"]))
        software = newest["software"]
        named = all(f.get("_names") for f in kem_lines)
        # Rows for another area (a management-plane row beside a root-of-trust row) name the same models again.
        names = first["model_or_series"].rstrip(".") if scope_text(first) else name_list(unique(
            f["model_or_series"].rstrip(".") for f in kem_lines if f["feature_area"] == first["feature_area"]))
        out.update({"Answer": "replace", "Release source": newest["source_url"], "PQC source": first["source_url"],
                    "PQC feature": "%s (%s)" % (label(FEATURE_AREA, first["feature_area"]),
                                                algorithm_text(first) or first["algorithms"])})
        if newest["source_url"] == part["lifecycle_url"] and not quoted_row(newest):
            # No supported-model list covers an older model; the vendor's lifecycle page names its last release.
            out["Why"] = ("The %s lifecycle page names %s as the last release for this model; ML-KEM key "
                          "exchange starts at %s." % (vendor_name, rn(newest["last_release"]),
                                                       rn(first["min_version"])))
        elif quoted_row(newest):
            out["Why"] = "%s ML-KEM key exchange starts at %s." % (note_text(newest), rn(first["min_version"]))
        else:
            out["Why"] = ("The newest %s whose supported-model list names this model is %s; ML-KEM key exchange "
                          "starts at %s." % (software, newest["last_release"], rn(first["min_version"])))
        if named:
            # Not every model on that release gets the feature: say whom the vendor names.
            out["Why"] = out["Why"][:-1] + ", and %s names it only for %s." % (vendor_name, names)
        if scope_text(first):
            out["Why"] += " " + scope_text(first)
        support = (" Its end of support is %s." % part["end_of_support"]) if part["end_of_support"] else (
            " Its end-of-support date is on the vendor's lifecycle page (%s)." % lifecycle_text(part)
            if lifecycle_text(part) else "")
        if scope_text(first) or named:
            # A release is not enough here: only the models the rows name get the feature.
            out["What to do"] = "Replace it with a model the vendor names for this feature: %s.%s" % (names, support)
        else:
            out["What to do"] = ("Replace it with a model that runs %s or later to get an ML-KEM key exchange.%s"
                                 % (rn(first["min_version"]), support))
        return out
    if eol:
        row = eol[0]
        # The page's own words, with its source; which models it covers is this repository's reading of it.
        reading = {"end-of-life": "which cannot run a release with an ML-KEM key exchange",
                   "replace-hardware": "which need new hardware for an ML-KEM key exchange"}
        out.update({"Answer": "replace", "PQC source": row["source_url"],
                    "Release source": newest["source_url"] if newest else ""})
        if first:
            out["PQC feature"] = "%s (%s)" % (label(FEATURE_AREA, first["feature_area"]),
                                              algorithm_text(first) or first["algorithms"])
        out["Why"] = "%s (%s). This repository reads it as covering %s, %s." % (
            page_statement(row), row["source_url"], (row["model_or_series"] or row["product_line"]).rstrip("."),
            reading[row["upgrade_path"]])
        support = (" Its end of support is %s." % part["end_of_support"]) if part["end_of_support"] else (
            " Its end-of-support date is on the vendor's lifecycle page (%s)." % lifecycle_text(part)
            if lifecycle_text(part) else "")
        out["What to do"] = (row["customer_action"].rstrip(".") + "." if row["customer_action"] else
                             "Replace it with a current model that has an ML-KEM key exchange.") + support
        scope = scope_text(next((k for k in kem_all if k["product_line"] == row["product_line"]
                                 and k["feature_area"] == row["feature_area"]), None))
        if scope:
            out["Why"] += " " + scope
        return out
    out["Answer"] = "unknown"
    if not rels:
        if stated:
            # The vendor states the feature for this model or its line; only the release it runs is not public.
            said, named_rows = [], [f for f in stated if f.get("_named")]
            for f in stated:
                said.append("%s states %s (%s) for %s%s (%s)." % (
                    vendor_name, label(FEATURE_AREA, f["feature_area"]),
                    algorithm_text(f) or f["algorithms"] or "algorithm not named",
                    part["model"] if f in named_rows else f["model_or_series"].rstrip("."),
                    " from " + f["min_version"] if f["min_version"] else "",
                    f["source_url"]))
            out["Why"] = " ".join(unique(said)) + (" No public release list names this model, so only the "
                                                   "release it runs is not known here.")
            out["PQC source"] = stated[0]["source_url"]
            first_min = next((f["min_version"] for f in stated if f["min_version"]), "")
            action = first_sentence(stated[0]["customer_action"]) if stated[0]["customer_action"] else ""
            out["What to do"] = ("Ask the vendor whether this model runs %s or later." % first_min if first_min
                                 else "Ask the vendor which release this model needs for it.") + (
                " " + action if action else "")
        else:
            out["Why"] = "No supported-release list in this repository names this model." + (
                " Catalog note: " + part["notes"] if part["notes"] else "")
            out["What to do"] = ("Ask the vendor which releases this model runs and whether any adds an ML-KEM key "
                                 "exchange.")
        for f in [f for f in unstated if f["notes"]][:0 if stated else 1]:
            out["Why"] += " " + full_sentence(lead_sentence(f["notes"]))
        return out
    out["Release source"] = newest["source_url"]
    own = []
    if general and first:
        out["Why"] = ("%s has an ML-KEM key exchange for %s on the models the vendor names, and this model is not "
                      "among them, though its newest release is %s." % (
                          rn(first["min_version"]), label(FEATURE_AREA, first["feature_area"]),
                          rn(newest["last_release"], newest["software"])))
        out["What to do"] = "Ask the vendor whether this model gets the ML-KEM key exchange, and in which release."
        out["PQC source"] = first["source_url"]
    elif kem_lines:
        out["Why"] = ("No general release lists this model; the vendor lists it only for a special build of "
                      "%s, which has no ML-KEM key exchange." % rn(newest["last_release"]))
        out["What to do"] = ("Ask the vendor which general release will support this model and whether it has "
                             "an ML-KEM key exchange.")
    else:
        # A vendor-file row that names this model and finds no statement gives the reason in its own words.
        own = [f for f in unstated if f["notes"] and f["product_line"] in lines | {part["product_line"]}][:1]
        out["Why"] = full_sentence(lead_sentence(own[0]["notes"])) if own else (
            "No %s page cited here names a generally available ML-KEM key exchange for %s." % (
                vendor_name, name_list(unique(r["product_line"] for r in rels))))
        out["What to do"] = "Watch the vendor page; ask the vendor for a release and date."
        planned = [f for f in planned if f["product_line"] in lines]
        if planned:
            # A row with a first release names it, with its feature areas; one without names what it covers.
            software_of = {r["product_line"]: r["software"] for r in rels}
            areas = {}
            for f in planned:
                key = (rn(f["min_version"], software_of.get(f["product_line"], "")) if version_key(f["min_version"])
                       else f["model_or_series"] or f["product_line"])
                areas.setdefault(key, [])
                if version_key(f["min_version"]):
                    areas[key] = unique(areas[key] + [label(FEATURE_AREA, f["feature_area"])])
            out["Why"] += " Announced or in preview: %s." % name_list(
                ["%s (%s)" % (k, ", ".join(v)) if v else k for k, v in areas.items()])
            out["PQC source"] = planned[0]["source_url"]
    # A vendor-file row that names this model and finds no statement says what it does and does not rest on.
    for f in [f for f in unstated if f["notes"] and f["product_line"] in lines | {part["product_line"]}][:1]:
        if f not in own:
            out["Why"] += " " + full_sentence(lead_sentence(f["notes"]))
    current = current or {}
    # A data sheet's minimum release says nothing about the newest branch's list.
    listed = [r for r in general if not minimum_row(r)]
    runs = unique((r["product_line"], r["software"]) for r in listed if (r["product_line"], r["software"]) in current)
    if runs and not any(current[(r["product_line"], r["software"])][0] == r["branch"] for r in listed):
        # Say only what the lists show: the newest branch's list does not name the model. Whether the vendor
        # dropped it or listed it elsewhere is not stated.
        out["_not_current"] = True
        mine = unique(release_name(s, max((r["last_release"] for r in listed if r["software"] == s), key=version_key),
                                   vendor_name) for _, s in runs)
        lists = unique("%s %s list (%s)" % (s, current[(line, s)][0], current[(line, s)][1]) for line, s in runs)
        out["Why"] += " Not on a current branch: the %s %s not name this model; its newest listed %s %s." % (
            name_list(lists, limit=len(lists)), "does" if len(lists) == 1 else "do",
            "release is" if len(mine) == 1 else "releases are", name_list(mine))
        dates = [("End of sale", part["end_of_sale"]), ("end of support", part["end_of_support"])]
        dates = ["%s %s" % d for d in dates if d[1]]
        if dates:
            out["Why"] += " %s." % "; ".join(dates)
        out["What to do"] = ("Ask the vendor whether this model is still supported and whether a release with an "
                             "ML-KEM key exchange will support it.")
    return out


def part_answers(registry, data, catalog, releases):
    """part-numbers.csv rows, vendor by vendor, in catalog order."""
    out = []
    for slug in sorted(catalog, key=lambda s: registry[s]["vendor"].lower()):
        rows = catalog[slug]
        keys = model_keys(rows)
        all_models = unique(r["model"] for r in rows)
        rel_by_model = {}
        for r in releases.get(slug, []):
            rel_by_model.setdefault(r["model"], []).append(r)
        # Every released ML-KEM row with a first version, including rows that name other models: the
        # first of them decides whether a model's newest release is too old.
        kem_all = [dict(r, _names=bool(named_models(r, keys, all_models))) for r in data.get(slug, [])
                   if r["availability"] == "ga" and r["pqc_key_exchange"] == "yes" and version_key(r["min_version"])]
        tops = {}  # product line: the newest release any model runs on it
        for r in releases.get(slug, []):
            if r["build"] == "general" and version_key(r["last_release"]) > version_key(tops.get(r["product_line"], "")):
                tops[r["product_line"]] = r["last_release"]
        current = {}  # (product line, software): (newest branch, the list of its newest release)
        for r in releases.get(slug, []):
            line = (r["product_line"], r["software"])
            if r["build"] == "general" and not minimum_row(r) and (
                    version_key(r["branch"]), version_key(r["last_release"])) > (
                    version_key(current.get(line, ("", ""))[0]), version_key(current.get(line, ("", "", ""))[2])):
                current[line] = (r["branch"], r["source_url"], r["last_release"])
        general, specific = [], {}
        pos = {id(r): i for i, r in enumerate(data.get(slug, []))}
        for r in data.get(slug, []):
            named = named_models(r, keys, all_models)
            for model in named:
                specific.setdefault(model, []).append(r)
            if not named:
                general.append(r)
        for part in rows:
            mine = specific.get(part["model"], [])
            features = [dict(r, _pos=pos[id(r)], _named=r in mine) for r in mine + general
                        if r["availability"] == "ga" and has_pqc_feature(r) and version_key(r["min_version"])]
            limits = [r for r in mine if r["availability"] in NO_FEATURE and version_key(r["min_version"])]
            planned = [r for r in general + mine if r["availability"] in ("announced", "preview")]
            line_keys = {part_key(part["product_line"]), part_key(part["model_family"])}
            # A none-found row speaks for a model it names, or for the model's series when it names exactly that.
            unstated = [r for r in mine + general if r["availability"] == "none-found"
                        and r["pqc_key_exchange"] != "n/a" and (r in mine or part_key(r["model_or_series"]) == part_key(
                            part["model_family"]))]
            stated = [dict(r, _named=r in mine) for r in mine + general if r["availability"] == "ga"
                      and r["source_access"] == "public" and r["source_type"] in ("vendor-docs", "vendor-announcement")
                      and r["pqc_key_exchange"] in ("yes", "unknown") and r["feature_area"] != "crypto-inventory"
                      and (r in mine or line_keys & {
                          part_key(t) for t in re.split(r"[,;/()]|\band\b", r["model_or_series"])})]
            eol = [dict(r, _named=r in mine) for r in general + mine
                   if r["availability"] == "not-supported" and r["upgrade_path"] in NO_UPGRADE
                   and r["source_access"] == "public"
                   and r["source_type"] in ("vendor-docs", "vendor-announcement")]
            out.append(answer_part(part, rel_by_model.get(part["model"], []), features, limits,
                                   registry[slug]["vendor"], planned, kem_all, current, eol, tops, unstated, stated))
    return out


def parts_csv(answers):
    return csv_text(PARTS_COLUMNS, answers)


def parts_page(slug, entry, answers):
    """vendors/<slug>-part-numbers.md: one line per model, grouped by answer."""
    by_model = OrderedDict()
    for a in answers:
        by_model.setdefault(a["Model"], []).append(a)
    counts = Counter(a["Answer"] for a in answers)
    model_counts = Counter(group[0]["Answer"] for group in by_model.values())
    out = ["# %s part numbers" % md(entry["vendor"]), "",
           "Can each %s part number get a post-quantum (ML-KEM) key exchange? %d part numbers and models from %d "
           "models: %s." % (md(entry["vendor"]), len(answers), len(by_model), ", ".join(
               "%s %d" % (label(PART_ANSWER, v).lower(), counts[v]) for v in PART_ANSWER if counts[v])), "",
           "Generated from [data/catalog/%s.csv](../data/catalog/%s.csv), [data/releases/%s.csv](../data/releases/%s.csv) "
           "and [data/vendors/%s.csv](../data/vendors/%s.csv); every part number with its sources is in "
           "[part-numbers.csv](../part-numbers.csv). The product page is [%s](%s.md)."
           % (slug, slug, slug, slug, slug, slug, md(entry["vendor"]), slug), ""]
    public = label(SOURCE_ACCESS, "public")
    gates = unique("%s: %s" % (a["Lifecycle access"].lower(), a["Lifecycle source"]) for a in answers
                   if a["Lifecycle source"] and a["Lifecycle access"] != public)
    if gates:
        out += ["End-of-sale and end-of-support dates are behind a %s." % md("; ".join(gates)), ""]
    sections = [("update", "Can get it by a software update", ["Model", "Model name", "Part numbers", "PQC release",
                                                                "Newest release", "End of support", "Limits"]),
                ("replace", "Needs replacement", ["Model", "Model name", "Part numbers", "Newest release",
                                                  "End of support", "Why"]),
                ("unknown", "Unknown", ["Model", "Model name", "Part numbers", "End of sale", "Why"])]
    for answer, title, columns in sections:
        groups = [g for g in by_model.values() if g[0]["Answer"] == answer]
        if not groups:
            continue
        rows = []
        for g in sorted(groups, key=lambda g: (g[0]["Product line"], version_key(g[0]["Model"]), g[0]["Model"])):
            parts = [a["Part number"] for a in g if part_key(a["Part number"]) != part_key(a["Model"])]
            rows.append({"Model": g[0]["Model"], "Model name": g[0]["Model name"],
                         "Part numbers": name_list(parts, limit=3) if parts else "",
                         "PQC release": g[0]["PQC release"], "Newest release": g[0]["Newest release"],
                         "Limits": g[0]["Limits"], "End of sale": g[0]["End of sale"],
                         "End of support": g[0]["End of support"], "Why": g[0]["Why"]})
        # A column with nothing in it for this vendor, such as gated end-of-support dates, is left out.
        columns = [c for c in columns if c == "Model" or any(r[c] for r in rows)]
        behind = sum(1 for g in groups if g[0].get("_not_current"))
        inferred = sum(1 for g in groups if g[0].get("_basis") == "minimum")
        meaning = PART_ANSWER[answer]["meaning"]
        if inferred:
            # The vendor publishes only a minimum release per model: say so before anything else.
            meaning = ("Inferred%s: %s publishes no public list of the models each release runs, so %s on a minimum "
                       "release the vendor states for each model. %s" % (
                           "" if inferred == len(groups) else " for %d of these models" % inferred,
                           md(entry["vendor"]), "these answers rest" if inferred == len(groups) else "their answers rest",
                           meaning))
        meaning += (
            " %d of these models are not on a current branch: their newest release is on an older branch than "
            "the newest one for their software." % behind if behind else "")
        out += ["## %s (%d models)" % (title, model_counts[answer]), "", meaning, "",
                "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
        out += ["| " + " | ".join(md(r[c]) for c in columns) + " |" for r in rows]
        out.append("")
    return "\n".join(out)


def parts_pages(registry, answers):
    pages = OrderedDict()
    by_vendor = OrderedDict()
    for a in answers:
        by_vendor.setdefault(a["Vendor"], []).append(a)
    slugs = {e["vendor"]: s for s, e in registry.items()}
    for vendor, group in by_vendor.items():
        slug = slugs[vendor]
        pages[PAGES_DIR / (slug + "-part-numbers.md")] = parts_page(slug, registry[slug], group)
    return pages


def parts_readme_block(registry, answers):
    if not answers:
        return "\nNo vendor has part-number data yet.\n"
    by_vendor = OrderedDict()
    for a in answers:
        by_vendor.setdefault(a["Vendor"], []).append(a)
    slugs = {e["vendor"]: s for s, e in registry.items()}
    out = ["", "| Vendor | Models | Part numbers and models | Update | Replace | Unknown |", "|---|---|---|---|---|---|"]
    for vendor, group in by_vendor.items():
        models = OrderedDict()
        for a in group:
            models.setdefault(a["Model"], a["Answer"])
        c = Counter(models.values())
        out.append("| [%s](vendors/%s-part-numbers.md) | %d | %d | %s | %s | %s |" % (
            md(vendor), slugs[vendor], len(models), len(group), c["update"] or "", c["replace"] or "",
            c["unknown"] or ""))
    out += ["", "Update, Replace and Unknown count models.", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ gaps

def gap_lines(rows):
    lines = []
    nothing = unique(r["product_line"] for r in rows if r["availability"] == "none-found")
    if nothing:
        lines.append("No public PQC information found for %s. Is PQC supported or planned, and from which release?"
                     % name_list(nothing, limit=12))
    asks = OrderedDict()
    for r in rows:
        if r["feature_area"] == "crypto-inventory" or r["availability"] in NO_FEATURE:
            continue
        key = "%s, %s" % (r["product_line"], label(FEATURE_AREA, r["feature_area"]))
        missing = asks.setdefault(key, [])
        if r["availability"] == "announced":
            checks = [(not r["announced_date"], "a target release or date")]
        else:
            checks = [
                (not r["min_version"], "the first release that has it"),
                (not r["pqc_algorithms"], "which algorithms"),
                (r["default_state"] == "unknown", "whether it is on by default"),
                (r["fips_interaction"] == "unknown", "how it behaves in FIPS mode"),
                (r["hybrid"] == "unknown", "whether it runs hybrid"),
                (r["crypto_agility"] == "unknown", "whether an update can change the algorithm"),
                (r["pqc_key_exchange"] == "unknown", "whether ML-KEM sets the session keys"),
                (r["implementation"] == "unknown", "whether PQC runs in hardware or software, and its throughput cost"),
            ]
        checks.append((r["upgrade_path"] == "unknown", "how installed gear gets it"))
        for needed, text in checks:
            if needed and text not in missing:
                missing.append(text)
    for key, missing in asks.items():
        if missing:
            lines.append("%s: please confirm %s." % (key, name_list(missing, limit=7)))
    for url in unique(r["source_url"] for r in rows if r["source_access"] in GATED_ACCESS):
        gated = [r for r in rows if r["source_url"] == url]
        lines.append("%s: details sit behind a %s (%s). Can they be published, or is there a public page?"
                     % (name_list([r["product_line"] for r in gated]), label(SOURCE_ACCESS, gated[0]["source_access"]).lower(), url))
    third = third_party_only(rows)
    if third:
        lines.append("%s: this is only on third-party pages. Is there vendor documentation to cite?"
                     % name_list(third))
    pre = unique(r["product_line"] for r in rows if any(
        ALGORITHMS.get(t, ("", False, ""))[2] == "pre-standard" for t in split_list(r["pqc_algorithms"])))
    if pre:
        lines.append("%s use pre-standard algorithms. Will an update move them to ML-KEM, ML-DSA or SLH-DSA?" % name_list(pre))
    return lines


def gaps_md(registry, data):
    out = ["# Open questions by vendor", "",
           "Generated by `tools/build.py` from `data/vendors/`. Do not edit by hand.", "",
           "For each vendor: the products with no public PQC information found, details behind a login or a "
           "sales contact, and facts the public sources leave out. Each list is short enough to paste into a "
           "message to the vendor. If you can answer one with a public link, see [CONTRIBUTING.md](CONTRIBUTING.md).", ""]
    for slug in ordered_vendors(registry, data):
        lines = gap_lines(data[slug])
        out += ["## " + md(registry[slug]["vendor"]), ""]
        out += [("- " + line) for line in lines] if lines else ["Nothing open."]
        out.append("")
    return "\n".join(out)


# ----------------------------------------------------------- README parts

def replace_block(text, name, content, where):
    pattern = re.compile(r"(<!-- BEGIN GENERATED: %s -->)(.*?)(<!-- END GENERATED: %s -->)"
                         % (re.escape(name), re.escape(name)), re.S)
    if not pattern.search(text):
        raise SystemExit("%s: missing the GENERATED: %s markers" % (where, name))
    return pattern.sub(lambda m: m.group(1) + content + m.group(3), text, count=1)


def readme_blocks(registry, data, answers=()):
    statuses = Counter(vendor_status(rows) for rows in data.values())
    counts = ["", "| Status | Vendors | Meaning |", "|---|---|---|"]
    counts += ["| %s | %d | %s |" % (STATUS[s]["label"], statuses.get(s, 0), STATUS[s]["meaning"]) for s in STATUS]
    counts.append("")

    ga = [r for rows in data.values() for r in shipping_rows(rows)]

    words = {"unknown": "not stated", "yes": "yes", "no": "PQC only", "field-updatable": "by update",
             "hardware": "hardware", "software": "software"}

    def tally(column, vocabulary):
        c = Counter(r[column] for r in ga)
        def word(v):
            text = vocabulary[v]["label"]
            return words.get(v, text[0].lower() + text[1:])
        return ", ".join("%s %d" % (word(v), c[v]) for v in vocabulary if c.get(v))
    built = ["",
             "Across the %d generally available PQC product rows (detection tooling left out):" % len(ga), "",
             "- On by default or opt-in: " + tally("default_state", DEFAULT_STATE) + ".",
             "- In FIPS mode: " + tally("fips_interaction", FIPS_INTERACTION) + ".",
             "- Algorithm family: " + tally("algorithm_family", ALGORITHM_FAMILY) + ".",
             "- Hybrid with a classical algorithm: " + tally("hybrid", HYBRID) + ".",
             "- How installed gear gets it: " + tally("upgrade_path", UPGRADE_PATH) + ".",
             "- Whether a later update can change the algorithm: " + tally("crypto_agility", CRYPTO_AGILITY) + ".",
             "- Where the PQC runs: " + tally("implementation", IMPLEMENTATION) + ".",
             ""]
    every = [r for rows in data.values() for r in rows]
    checked = [(slug, r["source_type"]) for slug, rows in data.items() for r in rows if r["claim_check"]]
    built += ["Claim checks, where a claim about a product and the vendor's documentation differ: %d rows from %d "
              "vendors. On %d of them the claim is on a third-party page, such as a reseller listing or a news "
              "report, and the claim check names it."
              % (len(checked), len({s for s, _ in checked}), sum(t == "third-party" for _, t in checked)), ""]
    kx = Counter(r["pqc_key_exchange"] for r in every)
    built += ["Key exchange across all %d product rows, including rows with no PQC feature:" % len(every), ""]
    built += ["- %s: %d" % (PQC_KEY_EXCHANGE[v]["label"], kx[v]) for v in PQC_KEY_EXCHANGE if kx.get(v)]
    built.append("")

    blocked = []
    for slug in sorted(data, key=lambda s: registry[s]["vendor"].lower()):
        rows = no_upgrade_rows(data[slug])
        if rows:
            names = unique(short_name(r) for r in rows)
            text = "; ".join(names[:3]) + ("; and %d more" % (len(names) - 3) if len(names) > 3 else "")
            blocked.append("- **%s**: %s. %s" % (md(registry[slug]["vendor"]), md(text), md_link(
                "Every model and its source", "vendors/%s.md#cant-be-upgraded" % slug)))
    if blocked:
        count = sum(len(no_upgrade_rows(rows)) for rows in data.values())
        blocked = ["", "%d product rows from %d vendors. Each vendor's page lists every model, what to do and "
                   "the source." % (count, len(blocked)), ""] + blocked
    else:
        blocked = ["", "No vendor in this list has said that installed gear will not get PQC."]
    blocked.append("")

    detection = [""]
    for slug in ordered_vendors(registry, data):
        rows = detection_rows(data[slug])
        if rows:
            names = name_list([product_name(r) for r in rows], limit=6)
            detection.append("- [%s](vendors/%s.md): %s. Status of its own products: %s." % (
                md(registry[slug]["vendor"]), slug, md(names), STATUS[vendor_status(data[slug])]["label"].lower()))
    detection.append("")

    table = ["", "| Vendor | Category | Status | Post-quantum ready | Not post-quantum ready | Can't be upgraded | Data |",
             "|---|---|---|---|---|---|---|"]
    for slug in ordered_vendors(registry, data):
        rows = data[slug]
        count = len(rows)
        table.append("| [%s](vendors/%s.md) | %s | %s | %s | %s | %s | [%d %s](data/vendors/%s.csv) |" % (
            md(registry[slug]["vendor"]), slug, md(", ".join(split_list(registry[slug]["category"]))),
            STATUS[vendor_status(rows)]["label"], len(ready_rows(rows)) or "", len(not_ready_rows(rows)) or "",
            len(no_upgrade_rows(rows)) or "", count, "row" if count == 1 else "rows", slug))
    table.append("")
    return {
        "vendor-count": str(len(data)),
        "status-counts": "\n".join(counts),
        "method": "\n".join(built),
        "cannot-upgrade": "\n".join(blocked),
        "detection-tools": "\n".join(detection),
        "vendor-table": "\n".join(table),
        "part-numbers": parts_readme_block(registry, list(answers)),
    }


def readme_text(registry, data, answers=()):
    text = README.read_text(encoding="utf-8")
    for name, content in readme_blocks(registry, data, answers).items():
        text = replace_block(text, name, content, rel(README))
    return text


def schema_text():
    text = SCHEMA_MD.read_text(encoding="utf-8")
    out = [""]
    for column, values in VOCABULARIES.items():
        out += ["### %s" % column, "", "| Value | Shown as | Meaning |", "|---|---|---|"]
        out += ["| `%s` | %s | %s |" % (v, d["label"], d["meaning"]) for v, d in values.items()]
        out.append("")
    out += ["### pqc_algorithms", "",
            "Separate names with `; `. Standing: *standard* is a NIST standard or IETF draft built on one; "
            "*pre-standard* is an older draft that does not interoperate with the final standard; "
            "*not-nist* is not a NIST standard; *mechanism* is not a PQC algorithm.", "",
            "| Name | Family | Hybrid | Standing | Meaning |", "|---|---|---|---|---|"]
    out += ["| `%s` | %s | %s | %s | %s |" % (name, fam, "yes" if hyb else "no", standing, meaning)
            for name, (fam, hyb, standing, meaning) in ALGORITHMS.items()]
    out += ["", "### category (data/registry.csv)", "", "One to three, separated by `; `.", "",
            "| Category | Covers |", "|---|---|"]
    out += ["| %s | %s |" % (c, d["meaning"]) for c, d in CATEGORY.items()]
    for title, values in (("kind (data/catalog)", PART_KIND), ("build (data/releases)", RELEASE_BUILD),
                          ("basis (data/releases)", RELEASE_BASIS), ("Answer (part-numbers.csv)", PART_ANSWER)):
        out += ["", "### " + title, "", "| Value | Shown as | Meaning |", "|---|---|---|"]
        out += ["| `%s` | %s | %s |" % (v, d["label"], d["meaning"]) for v, d in values.items()]
    out += ["", "### Vendor status (derived)", "", "| Status | Rule |", "|---|---|"]
    out += ["| %s | %s |" % (d["label"], d["meaning"]) for d in STATUS.values()]
    out.append("")
    return replace_block(text, "vocabularies", "\n".join(out), rel(SCHEMA_MD))


def generated(registry, data, parts):
    catalog, releases = parts
    answers = part_answers(registry, data, catalog, releases)
    files = OrderedDict([
        (VENDORS_CSV, vendors_csv(registry, data)),
        (PRODUCTS_CSV, products_csv(registry, data)),
        (PARTS_CSV, parts_csv(answers)),
        (GAPS_MD, gaps_md(registry, data)),
        (README, readme_text(registry, data, answers)),
        (SCHEMA_MD, schema_text()),
    ])
    files.update(vendor_pages(registry, data, with_parts=set(catalog)))
    files.update(parts_pages(registry, answers))
    return files


def stale_pages(files):
    return [p for p in sorted(PAGES_DIR.glob("*.md")) if p not in files] if PAGES_DIR.exists() else []


# ---------------------------------------------------------------- import

ALIASES = {
    "default_state": {"default-on": "on", "on by default": "on", "enabled": "on", "not stated": "unknown",
                      "na": "n/a", "": "unknown"},
    "fips_interaction": {"not stated": "unknown", "na": "n/a", "": "unknown", "blocked": "not-in-fips-mode",
                         "allowed": "compatible"},
    "availability": {"none found": "none-found", "generally available": "ga", "planned": "announced",
                     "not supported": "not-supported", "unsupported": "not-supported"},
    "source_access": {"none found": "none-found", "": "none-found"},
    "algorithm_family": {"": "unknown", "none": "n/a", "na": "n/a"},
    "hybrid": {"": "unknown", "none": "n/a", "na": "n/a"},
    "crypto_agility": {"": "unknown", "none": "n/a", "na": "n/a", "software-updatable": "field-updatable",
                       "firmware-updatable": "field-updatable"},
    "upgrade_path": {"none": "none-announced", "eol": "end-of-life", "end of life": "end-of-life",
                     "replace hardware": "replace-hardware", "software update": "software-update",
                     "firmware update": "firmware-update", "enable setting": "enable-setting"},
}


ANNOUNCEMENT_PATH = re.compile(r"/(?:blogs?|news|newsroom|press|press-releases?|pressroom|media-center|"
                               r"events?|stories|community|webinars?)(?:/|$|[-.])", re.I)


def derive_source_type(url, domains):
    """vendor-docs, vendor-announcement or third-party, from the URL's host and path."""
    if not url:
        return ""
    archived = re.match(r"^https?://web\.archive\.org/web/[^/]+/(https?://.+)$", url)
    if archived:
        url = archived.group(1)
    match = re.match(r"^https?://([^/:?#]+)([^?#]*)", url)
    if not match:
        return "third-party"
    host, path = match.group(1).lower(), match.group(2)
    for entry in domains:
        domain, _, prefix = entry.partition("/")
        if host == domain or host.endswith("." + domain):
            if prefix and not path.lower().startswith("/" + prefix.lower()):
                continue
            first = host.split(".")[0]
            if first in ("blog", "blogs", "news", "newsroom", "community", "investor", "investors") \
                    or ANNOUNCEMENT_PATH.search(path):
                return "vendor-announcement"
            return "vendor-docs"
    return "third-party"


def normalize_key(text):
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"\(.*?\)", "", text.lower()))


def match_slug(path, vendor_names, registry):
    stem = Path(path).stem
    if stem in registry:
        return stem
    keys = {normalize_key(e["vendor"]): s for s, e in registry.items()}
    keys.update({normalize_key(s): s for s in registry})
    for name in [stem] + list(vendor_names):
        slug = keys.get(normalize_key(name))
        if slug:
            return slug
    return None


def import_rows(path, registry):
    """Read one import CSV by header name and return (slug, rows, notes)."""
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = [h.strip() for h in (reader.fieldnames or [])]
        reader.fieldnames = header
        raw = list(reader)
    notes = []
    missing_base = [c for c in BASE_COLUMNS if c not in header]
    if missing_base:
        raise SystemExit("%s: missing import columns: %s" % (path, ", ".join(missing_base)))
    missing = [c for c in IMPORT_COLUMNS if c not in header]
    if missing:
        notes.append("missing columns filled: " + ", ".join(missing))
    extra = [c for c in header if c not in COLUMNS]
    if extra:
        notes.append("extra columns dropped: " + ", ".join(extra))
    slug = match_slug(path, {r.get("vendor", "") for r in raw}, registry)
    if not slug:
        raise SystemExit("%s: no matching vendor in data/registry.csv; add it there first" % path)
    domains = split_list(registry[slug]["domains"])
    changed = Counter()
    rows = []
    for record in raw:
        row = OrderedDict((c, (record.get(c) or "").strip()) for c in COLUMNS)
        row["vendor"] = registry[slug]["vendor"]
        for column, aliases in ALIASES.items():
            value = row[column].lower() if column in VOCABULARIES else row[column]
            row[column] = aliases.get(value, value)
        if row["availability"] in ("ga", "preview", "announced") and row["feature_area"] != "crypto-inventory" \
                and not row["pqc_algorithms"]:
            row["pqc_algorithms"] = "; ".join(extract_algorithms(row["algorithms"]))
        normalize_row(row, domains, changed)
        rows.append(row)
    notes += ["%d x %s" % (n, what) for what, n in sorted(changed.items())]
    return slug, rows, notes


DRAFT_KYBER_ACTION = "Its Kyber key exchange is a pre-standard draft, not ML-KEM, and does not interoperate with ML-KEM peers."
OTHER_KEM_ACTION = "Its key exchange (%s) is post-quantum but not ML-KEM, and does not interoperate with ML-KEM peers."


def normalize_row(row, domains, changed):
    """Apply the import rules to one row in place, counting each change in changed."""
    def put(column, value, why):
        if row[column] != value:
            changed["%s %s (%s)" % (column, "cleared" if not value else "set to " + value, why)] += 1
            row[column] = value

    if not row["source_url"] and row["source_access"] == "public" and row["availability"] == "none-found":
        put("source_access", "none-found", "no URL")
    if row["source_url"] and row["source_access"] == "none-found":
        put("source_access", "public", "a URL is given")
    if not has_pqc_feature(row) and row["pqc_algorithms"]:
        put("pqc_algorithms", "", "no PQC feature on the row")
    tokens = canonical_tokens(split_list(row["pqc_algorithms"]))
    if [t for t in split_list(row["pqc_algorithms"]) if t in ALGORITHMS] != tokens:
        put("pqc_algorithms", "; ".join(tokens), "canonical names")
    family = algorithm_family(tokens)
    if family:
        put("algorithm_family", family, "from pqc_algorithms")
    if any(ALGORITHMS[t][1] for t in tokens):
        put("hybrid", "yes", "hybrid name in pqc_algorithms")
    mechanisms_only = bool(tokens) and all(ALGORITHMS[t][0] == "n/a" for t in tokens)
    if not has_pqc_feature(row):
        for column in FEATURE_DETAIL:
            put(column, "n/a", "no PQC feature")
        if row["pqc_key_exchange"] in ("yes", "non-standard-pqc"):
            put("pqc_key_exchange", "unknown", "no PQC feature")
    elif not mechanisms_only:
        for column in FEATURE_DETAIL:
            if row[column] == "n/a":
                put(column, "unknown", "row has a PQC feature")
    kem = [t for t in tokens if is_key_exchange(t)]
    other = [t for t in tokens if is_other_pq_kem(t)]
    exchange = row["pqc_key_exchange"]
    if has_pqc_feature(row) and row["availability"] in ("ga", "preview"):
        if other and not kem and exchange in ("yes", "no"):
            put("pqc_key_exchange", "non-standard-pqc", "post-quantum key exchange that is not ML-KEM")
            if not NON_STANDARD_SAID.search(row["customer_action"]):
                if all(is_draft_kyber(t) for t in other):
                    sentence = DRAFT_KYBER_ACTION
                else:
                    sentence = OTHER_KEM_ACTION % ", ".join(other)
                row["customer_action"] = (row["customer_action"].rstrip() + " " + sentence).strip()
    if row["pqc_key_exchange"] == "yes" and not kem:
        put("pqc_key_exchange", "unknown", "no ML-KEM named on the row")
    if not row["upgrade_path"]:
        put("upgrade_path", "none-announced" if row["availability"] == "none-found" else "unknown", "empty")
    elif row["upgrade_path"] == "n/a":
        put("upgrade_path", "none-announced" if row["availability"] in NO_FEATURE else "unknown", "was n/a")
    if row["availability"] in NO_FEATURE and row["upgrade_path"] == "enable-setting":
        put("upgrade_path", "none-announced", "nothing to turn on")
    if row["availability"] == "announced" and row["upgrade_path"] == "enable-setting":
        put("upgrade_path", "software-update", "announced, so a later release brings the setting")
    if not row["source_type"]:
        row["source_type"] = derive_source_type(row["source_url"], domains)


def coverage(old_rows, new_rows):
    """Old claims (not none-found) that no new row seems to cover."""
    def words(text):
        return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2}
    lost = []
    new_urls = {r["source_url"] for r in new_rows}
    for old in old_rows:
        if old["availability"] == "none-found":
            continue
        if old["source_url"] and old["source_url"] in new_urls:
            continue
        ow = words(old["product_line"])
        if any(r["feature_area"] == old["feature_area"] and ow and len(ow & words(r["product_line"])) >= max(1, len(ow) // 2)
               for r in new_rows):
            continue
        lost.append(old)
    old_urls = unique(r["source_url"] for r in old_rows if r["source_url"])
    dropped_urls = [u for u in old_urls if u not in new_urls]
    return lost, dropped_urls


def cmd_import(args):
    problems = Problems()
    registry = load_registry(problems)
    if problems:
        print("\n".join(problems.items))
        return 1
    for path in args.files:
        slug, rows, notes = import_rows(path, registry)
        target = DATA_DIR / (slug + ".csv")
        print("== %s -> %s (%d rows)" % (path, rel(target), len(rows)))
        for note in notes:
            print("   note: " + note)
        if target.exists():
            _, header, raw = read_csv(target)
            old = [OrderedDict(zip(header, v)) for _, v in raw]
            lost, dropped = coverage(old, rows)
            for r in lost:
                print("   CHECK old claim not matched: %s | %s | %s | %s" % (
                    r["product_line"], r["feature_area"], r["availability"], r["notes"][:100]))
            for url in dropped:
                print("   CHECK old source not cited: %s" % url)
        for r in rows:
            if r["availability"] in ("ga", "preview", "announced"):
                flag = "?" if re.search(r"\(|\bnot?\b|\bnone\b|previous|planned|context|relevant", r["algorithms"], re.I) else " "
                print("   %s %-9s %-16s %-28s <- %s" % (flag, r["availability"], r["feature_area"],
                                                        r["pqc_algorithms"] or "-", r["algorithms"][:90]))
        if not args.dry_run:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            target.write_text(csv_text(COLUMNS, rows), encoding="utf-8")
    if args.dry_run:
        return 0
    registry, data, problems = load_all()
    if problems:
        print("\n".join(problems.items))
        return 1
    print("import done; validate passed")
    return 0


# ------------------------------------------------------------- commands

def parts_summary(parts):
    catalog, releases = parts
    return "%d part numbers and models for %d vendors, %d release rows" % (
        sum(len(r) for r in catalog.values()), len(catalog), sum(len(r) for r in releases.values()))


def check_part_lookup(registry, data, parts, problems):
    """Send every catalog part number through tools/match_inventory.py, as written and after the vendor's name,
    as an inventory line with no version. Each must come back as its own model with the answer part-numbers.csv
    gives it. Returns how many lookups ran."""
    import match_inventory  # tools/ is on the path: this file runs from there
    catalog, releases = parts
    slugs = {e["vendor"]: s for s, e in registry.items()}
    answers = {(slugs[a["Vendor"]], a["Part number"]): a for a in part_answers(registry, data, catalog, releases)}
    lookup = (catalog, answers, match_inventory.part_index(catalog))
    checked = 0
    for slug, rows in catalog.items():
        vendor = registry[slug]["vendor"]
        for row in rows:
            want = answers[(slug, row["part_number"])]
            for text in (row["part_number"], "%s %s" % (vendor, row["part_number"])):
                line = {"vendor": vendor, "model": "", "part": text, "version": "", "quantity": "", "location": ""}
                got = match_inventory.match(line, registry, data, lookup)
                checked += 1
                model = (got.get("part") or {}).get("Model", "")
                if got["verdict"] != want["Answer"] or model != want["Model"]:
                    problems.add(rel(CATALOG_DIR / (slug + ".csv")),
                                 "inventory lookup of %r gives %s%s, not %s for %s" % (
                                     text, got["verdict"], " for " + model if model else " from the product rows",
                                     want["Answer"], want["Model"]))
    return checked


def check_release_reach(data, releases, problems):
    """A released ML-KEM row for a product line with release rows needs a release row that reaches its first
    version; otherwise the release file is behind the vendor file and no answer can rest on it."""
    for slug, rows in releases.items():
        lines = {}
        for r in rows:
            if r["build"] == "general":
                lines.setdefault(r["product_line"], []).append(r)
        for f in data.get(slug, []):
            if f["availability"] != "ga" or f["pqc_key_exchange"] != "yes" or not version_key(f["min_version"]):
                continue
            on_line = lines.get(f["product_line"])
            if on_line and not any(reach(f["min_version"], r) for r in on_line):
                problems.add(rel(RELEASES_DIR / (slug + ".csv")),
                             "no general release of %s reaches %s, the first release of its ML-KEM row in "
                             "data/vendors/%s.csv; add the releases that have it" % (
                                 f["product_line"], f["min_version"], slug))


def check_general_rows(data, catalog, releases, problems):
    """A released ML-KEM row that names no catalog model applies to every model on its product line. When the
    line has more than one such row for a feature and one of them names a model family, the families would
    borrow each other's release and advice: such a row must name its catalog models."""
    for slug, rows in catalog.items():
        keys, all_models = model_keys(rows), unique(r["model"] for r in rows)
        families = {}
        for r in rows:
            families.setdefault(r["product_line"], set()).add(part_key(r["model_family"]))
        lines = {r["product_line"] for r in releases.get(slug, [])}
        general = {}
        for i, f in enumerate(data.get(slug, []), start=2):
            if f["availability"] == "ga" and f["pqc_key_exchange"] == "yes" and version_key(f["min_version"]) \
                    and f["product_line"] in lines and not named_models(f, keys, all_models):
                text = part_key(f["model_or_series"])
                general.setdefault((f["product_line"], f["feature_area"]), []).append(
                    (i, any(k and k in text for k in families.get(f["product_line"], ()))))
        for (line, area), found in general.items():
            family_rows = [i for i, fam in found if fam]
            if len(found) > 1 and family_rows:
                problems.add(rel(DATA_DIR / (slug + ".csv")),
                             "rows %s name a model family of %s but no catalog model, so each %s ML-KEM row applies "
                             "to every model on the line; name the models in model_or_series" % (
                                 ", ".join(map(str, family_rows)), line, area))


# A dotted release number, such as 13.8.3 or 26.7 in 26.7.R1.
DOTTED_RELEASE = re.compile(r"\d+(?:\.\d+)+")


def check_min_versions(data, releases, problems):
    """The build orders a min_version by every number in it, so "Firmware 13.8.3 and Security World 13.9.3" reads as
    one release past 13.8.3. On a product line with release rows, a min_version holds one release; the rest go in
    notes."""
    for slug, rels in releases.items():
        lines = {r["product_line"] for r in rels}
        for i, f in enumerate(data.get(slug, []), start=2):
            found = unique(DOTTED_RELEASE.findall(f["min_version"]))
            if f["product_line"] in lines and len(found) > 1:
                problems.add("%s:%d" % (rel(DATA_DIR / (slug + ".csv")), i),
                             "min_version %r holds %d releases (%s); give the one the release rows are compared with "
                             "and put the rest in notes" % (f["min_version"], len(found), ", ".join(found)))


def cmd_validate(args):
    registry, data, problems = load_all()
    parts = load_parts(registry, data, problems)
    check_docs(problems)
    if not problems.items:
        check_release_reach(data, parts[1], problems)
        check_general_rows(data, parts[0], parts[1], problems)
        check_min_versions(data, parts[1], problems)
    lookups = 0 if problems.items else check_part_lookup(registry, data, parts, problems)
    if problems:
        print("\n".join(problems.items))
        print("%d problem(s)" % len(problems.items))
        return 1
    print("ok: %d vendors, %d rows; %s; %d part-number lookups give their own answer" % (
        len(data), sum(len(r) for r in data.values()), parts_summary(parts), lookups))
    return 0


def cmd_fmt(args):
    if REGISTRY.exists():
        _, header, raw = read_csv(REGISTRY)
        if header == REGISTRY_COLUMNS:
            entries = [OrderedDict(zip(header, v)) for _, v in raw if len(v) == len(header)]
            REGISTRY.write_text(csv_text(REGISTRY_COLUMNS, sorted(entries, key=lambda e: e["slug"])), encoding="utf-8")
    for path in sorted(DATA_DIR.glob("*.csv")):
        _, header, raw = read_csv(path)
        if header != COLUMNS or any(len(v) != len(COLUMNS) for _, v in raw):
            print("skipped %s: header or row length is wrong; run validate" % rel(path))
            continue
        rows = [OrderedDict((c, v.strip()) for c, v in zip(COLUMNS, values)) for _, values in raw]
        path.write_text(csv_text(COLUMNS, rows), encoding="utf-8")
    for directory, columns in ((CATALOG_DIR, CATALOG_COLUMNS), (RELEASES_DIR, RELEASE_COLUMNS)):
        for path in sorted(directory.glob("*.csv")) if directory.exists() else []:
            _, header, raw = read_csv(path)
            if header != columns or any(len(v) != len(columns) for _, v in raw):
                print("skipped %s: header or row length is wrong; run validate" % rel(path))
                continue
            rows = [OrderedDict((c, v.strip()) for c, v in zip(columns, values)) for _, values in raw]
            path.write_text(csv_text(columns, rows), encoding="utf-8")
    return cmd_validate(args)


def cmd_build(args):
    registry, data, problems = load_all()
    parts = load_parts(registry, data, problems)
    if problems:
        print("\n".join(problems.items))
        print("not built: fix the problems above first")
        return 1
    files = generated(registry, data, parts)
    PAGES_DIR.mkdir(exist_ok=True)
    for path, content in files.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            print("wrote " + rel(path))
    for path in stale_pages(files):
        path.unlink()
        print("removed " + rel(path))
    print("ok: %d vendors, %d rows; %s" % (len(data), sum(len(r) for r in data.values()), parts_summary(parts)))
    return 0


def cmd_check(args):
    registry, data, problems = load_all()
    parts = load_parts(registry, data, problems)
    check_docs(problems)
    if problems:
        print("\n".join(problems.items))
        return 1
    files = generated(registry, data, parts)
    stale = [rel(p) for p, c in files.items() if not p.exists() or p.read_text(encoding="utf-8") != c]
    stale += [rel(p) + " (no vendor file)" for p in stale_pages(files)]
    if stale:
        print("out of date: " + ", ".join(stale) + "\nrun: python3 tools/build.py build")
        return 1
    print("ok: generated files are current")
    return 0


def cmd_gaps(args):
    registry, data, problems = load_all()
    if args.slug not in data:
        print("unknown vendor slug %r" % args.slug)
        return 1
    print("%s: open questions" % registry[args.slug]["vendor"])
    for line in gap_lines(data[args.slug]):
        print("- " + line)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")
    sub.required = True
    sub.add_parser("validate").set_defaults(func=cmd_validate)
    sub.add_parser("fmt").set_defaults(func=cmd_fmt)
    sub.add_parser("build").set_defaults(func=cmd_build)
    sub.add_parser("check").set_defaults(func=cmd_check)
    gaps = sub.add_parser("gaps")
    gaps.add_argument("slug")
    gaps.set_defaults(func=cmd_gaps)
    imp = sub.add_parser("import")
    imp.add_argument("files", nargs="+")
    imp.add_argument("--dry-run", action="store_true", help="report only; write nothing")
    imp.set_defaults(func=cmd_import)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
