#!/usr/bin/env python3
"""Check which key exchange your own TLS and SSH servers negotiate.

    python3 tools/pqc_probe.py intranet.example.com
    python3 tools/pqc_probe.py vpn.example.com:8443 ssh://jump.example.com
    python3 tools/pqc_probe.py --file servers.txt --csv > results.csv

TEST ONLY SYSTEMS YOU OWN OR ARE AUTHORIZED TO TEST. The tool makes one TLS
handshake or one SSH key exchange per endpoint you list, one after another. It
does not scan: ranges, wildcards and lists of more than 25 endpoints are refused,
and the pause between endpoints is at least one second.

Each endpoint is one of:

    host                    TLS on port 443
    host:port               TLS, or SSH when the port is 22
    tls://host[:port]       TLS (default port 443)
    ssh://host[:port]       SSH (default port 22)

TLS: the client offers the post-quantum hybrid groups X25519MLKEM768,
SecP256r1MLKEM768 and SecP384r1MLKEM1024 together with classical groups, and
reports the group the server picks. Needs OpenSSL 3.5 or later.
SSH: the client prefers mlkem768x25519-sha256 and sntrup761x25519-sha512 and
reports the key exchange the server agrees to, read from the client's verbose
output. It stops at the host-key check, after the key exchange and before any
authentication request, so it never logs in and sends no user name. Needs
OpenSSH 9.9 or later.

IKEv2 / IPsec is not covered; docs/test-your-own.md says how to check it on a
device.

Standard library only, Python 3.8 or later. It runs the local `openssl` and
`ssh` programs with argument lists, never through a shell, and sends nothing
anywhere except those handshakes. Field meanings: docs/test-your-own.md.
"""

import argparse
import csv
import datetime
import ipaddress
import os
import re
import subprocess
import sys
import time

TOOL_VERSION = "1.1"

NOTICE = ("Test only systems you own or are authorized to test. One handshake per endpoint, "
          "no scanning.")

MIN_OPENSSL = (3, 5)
MIN_OPENSSH = (9, 9)

PQ_GROUPS = ["X25519MLKEM768", "SecP256r1MLKEM768", "SecP384r1MLKEM1024"]
CLASSICAL_GROUPS = ["X25519", "secp256r1", "secp384r1"]

MAX_ENDPOINTS = 25
MIN_DELAY = 1.0
DEFAULT_DELAY = 1.0
DEFAULT_TIMEOUT = 15

FIELDS = ["endpoint", "protocol", "negotiated_key_exchange", "post_quantum", "note",
          "observed_at", "tool_version"]

HOST_RE = re.compile(r"^(?=.{1,253}$)[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
                     r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*$")


class ProbeError(Exception):
    """A problem that stops one endpoint or the whole run, with a message a reader can act on."""


class Target:
    def __init__(self, kind, host, port):
        self.kind = kind
        self.host = host
        self.port = port

    @property
    def is_ip(self):
        try:
            ipaddress.ip_address(self.host)
            return True
        except ValueError:
            return False

    @property
    def label(self):
        host = "[%s]" % self.host if ":" in self.host else self.host
        return "%s:%d" % (host, self.port)


def parse_target(text, default_kind=None):
    """Turn 'host', 'host:port', 'tls://host:port' or 'ssh://host' into a Target."""
    original = text
    text = text.strip()
    kind = default_kind
    for prefix in ("tls", "ssh"):
        if text.lower().startswith(prefix + "://"):
            kind = prefix
            text = text[len(prefix) + 3:]
    if not text or any(ch in text for ch in "/*?,; \t"):
        raise ProbeError("%r is not a single host: ranges, wildcards and CIDR blocks are refused" % original)
    port = None
    if text.startswith("["):
        host, _, rest = text[1:].partition("]")
        if rest.startswith(":"):
            port = rest[1:]
        elif rest:
            raise ProbeError("%r is not a valid endpoint" % original)
    elif text.count(":") == 1:
        host, port = text.split(":")
    else:
        host = text
    if port is not None:
        if not port.isdigit() or not 0 < int(port) < 65536:
            raise ProbeError("%r has an invalid port" % original)
        port = int(port)
    try:
        ipaddress.ip_address(host)
    except ValueError:
        if re.fullmatch(r"[\d.\-]+", host):
            raise ProbeError("%r looks like an address range: ranges are refused" % original)
        if not HOST_RE.match(host):
            raise ProbeError("%r is not a valid host name" % original)
    if kind is None:
        kind = "ssh" if port == 22 else "tls"
    if port is None:
        port = 22 if kind == "ssh" else 443
    return Target(kind, host, port)


def limit_arg(text):
    """argparse type for --limit: 1 to MAX_ENDPOINTS."""
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError("%r is not a whole number" % text)
    if not 1 <= value <= MAX_ENDPOINTS:
        raise argparse.ArgumentTypeError("must be from 1 to %d: this tool checks the systems you name and does "
                                         "not scan" % MAX_ENDPOINTS)
    return value


def delay_arg(text):
    """argparse type for --delay: at least MIN_DELAY seconds."""
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError("%r is not a number" % text)
    if not value >= MIN_DELAY:
        raise argparse.ArgumentTypeError("must be at least %g second between endpoints" % MIN_DELAY)
    return value


def run(args, timeout, stdin=b""):
    """Run a program with an argument list and return its combined output."""
    try:
        done = subprocess.run(args, input=stdin, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              timeout=timeout, shell=False)
    except FileNotFoundError:
        raise ProbeError("cannot run %r: not found; install it or pass its path with --openssl or --ssh" % args[0])
    except subprocess.TimeoutExpired:
        raise ProbeError("timed out after %d seconds" % timeout)
    return done.stdout.decode("utf-8", "replace")


def tool_version(args, pattern, minimum, what, hint):
    """Return (version tuple, version text) of a client program, or raise ProbeError if it is too old."""
    out = run(args, 10)
    match = re.search(pattern, out)
    if not match:
        raise ProbeError("%s: cannot read the version from %r. %s" % (what, out.strip()[:80], hint))
    version = (int(match.group(1)), int(match.group(2)))
    if version < minimum:
        raise ProbeError("%s %d.%d is too old: version %d.%d or later is needed to offer post-quantum key "
                         "exchange. %s" % (what, version[0], version[1], minimum[0], minimum[1], hint))
    return version, match.group(0)


def openssl_info(binary):
    out = run([binary, "version"], 10)
    if "LibreSSL" in out or "BoringSSL" in out:
        raise ProbeError("%s: this probe needs OpenSSL 3.5 or later; LibreSSL and BoringSSL are not supported" % out.strip())
    return tool_version([binary, "version"], r"OpenSSL (\d+)\.(\d+)(?:\.\d+)?", MIN_OPENSSL, "OpenSSL",
                        "Use a newer build and pass it with --openssl.")


def ssh_info(binary):
    version, text = tool_version([binary, "-V"], r"OpenSSH_(\d+)\.(\d+)(?:p\d+)?", MIN_OPENSSH, "OpenSSH",
                                 "Use a newer build and pass it with --ssh.")
    return version, text.replace("_", " ")


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --------------------------------------------------------------------- TLS

def classify_group(name):
    """yes: ML-KEM, alone or in a hybrid. non-standard: a draft Kyber group. no: anything else."""
    lowered = name.lower().replace("-", "").replace("_", "")
    if "mlkem" in lowered:
        return "yes"
    if "kyber" in lowered:
        return "non-standard"
    return "no"


def short_failure(output):
    """One plain sentence for why a connection or handshake did not complete."""
    low = output.lower()
    if "connection refused" in low:
        return "connection refused: nothing is listening on that port"
    if "name or service not known" in low or "getaddrinfo" in low or "nodename nor servname" in low \
            or "temporary failure in name resolution" in low or "does not resolve" in low:
        return "the name did not resolve"
    if "no route to host" in low or "network is unreachable" in low:
        return "no route to the host"
    if "connection timed out" in low or "timed out" in low:
        return "the connection timed out"
    if "handshake failure" in low or "alert" in low or "unexpected eof" in low or "connection reset" in low \
            or "wrong version number" in low:
        return ("the server or a device in the path ended the handshake; some older servers and middleboxes "
                "fail on the larger ClientHello that post-quantum groups need")
    for line in output.splitlines():
        if "error" in line.lower():
            return line.strip()[:120]
    return "the handshake did not complete"


def tls_handshake(openssl, target, groups, timeout):
    """One handshake. Returns (protocol, group) or raises ProbeError."""
    cmd = [openssl, "s_client", "-connect", "%s:%d" % ("[%s]" % target.host if ":" in target.host else target.host,
                                                        target.port),
           "-brief", "-groups", ":".join(groups)]
    cmd += ["-noservername"] if target.is_ip else ["-servername", target.host]
    out = run(cmd, timeout)
    if "CONNECTION ESTABLISHED" not in out or "Protocol version:" not in out:
        raise ProbeError(short_failure(out))
    protocol = re.search(r"^Protocol version: (\S+)", out, re.M).group(1)
    group = re.search(r"^Negotiated TLS1\.3 group: (\S+)", out, re.M)
    if group:
        name = group.group(1)
    else:
        temp = re.search(r"^(?:Peer|Server) Temp Key: (.+)$", out, re.M)
        name = re.sub(r",?\s*\d+ bits$", "", temp.group(1)).replace(", ", " ").strip() if temp else "unknown"
    return protocol.replace("TLSv", "TLS "), name


def probe_tls(openssl, target, timeout, also_pq_only=False):
    mixed = PQ_GROUPS + CLASSICAL_GROUPS
    protocol, group = tls_handshake(openssl, target, mixed, timeout)
    answer = classify_group(group)
    if answer == "yes":
        note = "The server chose %s when the client also offered classical groups." % group
        if "hybrid" not in group.lower() and group.upper().startswith("MLKEM"):
            note = "The server chose pure ML-KEM (%s) with no classical group beside it." % group
    elif answer == "non-standard":
        note = "The server chose a draft Kyber group, not the final ML-KEM standard."
    elif protocol != "TLS 1.3":
        note = "The server negotiated %s. Post-quantum key exchange needs TLS 1.3." % protocol
    else:
        note = ("The server chose %s although the client also offered post-quantum groups. Strong AES does not "
                "change this: the session key came from a classical exchange." % group)
    if answer == "no" and protocol == "TLS 1.3" and also_pq_only:
        try:
            _, only = tls_handshake(openssl, target, PQ_GROUPS, timeout)
        except ProbeError:
            note += " With only post-quantum groups offered the handshake failed, so the server does not support them."
        else:
            note += (" With only post-quantum groups offered the server chose %s: it supports post-quantum key "
                     "exchange but prefers a classical group when both are offered." % only)
    return protocol, group, answer, note


# --------------------------------------------------------------------- SSH

def classify_kex(name):
    lowered = name.lower()
    if "mlkem" in lowered:
        return "yes"
    if "sntrup" in lowered:
        return "non-standard"
    return "no"


def ssh_offer(ssh, timeout):
    """The key exchange list the client offers: post-quantum first, then every classical one it knows."""
    names = run([ssh, "-Q", "kex"], timeout).split()
    first = [n for n in names if "mlkem" in n] + [n for n in names if "sntrup" in n]
    if not any("mlkem" in n for n in first):
        raise ProbeError("this ssh client has no ML-KEM key exchange: OpenSSH %d.%d or later is needed" % MIN_OPENSSH)
    return first + [n for n in names if n not in first]


def probe_ssh(ssh, target, timeout):
    offer = ssh_offer(ssh, timeout)
    cmd = [ssh, "-v", "-F", os.devnull,
           "-o", "BatchMode=yes", "-o", "PreferredAuthentications=none", "-o", "PubkeyAuthentication=no",
           "-o", "PasswordAuthentication=no", "-o", "KbdInteractiveAuthentication=no",
           "-o", "GSSAPIAuthentication=no", "-o", "IdentityAgent=none", "-o", "ForwardAgent=no",
           "-o", "ClearAllForwardings=yes", "-o", "StrictHostKeyChecking=yes",
           "-o", "UserKnownHostsFile=" + os.devnull, "-o", "GlobalKnownHostsFile=" + os.devnull,
           "-o", "CheckHostIP=no", "-o", "UpdateHostKeys=no",
           "-o", "ConnectTimeout=%d" % timeout, "-o", "KexAlgorithms=" + ",".join(offer),
           "-p", str(target.port), target.host, "exit"]
    out = run(cmd, timeout + 5)
    kex = re.search(r"kex: algorithm: (\S+)", out)
    if not kex:
        low = out.lower()
        if "connection refused" in low:
            raise ProbeError("connection refused: nothing is listening on that port")
        if "could not resolve" in low or "name or service not known" in low:
            raise ProbeError("the name did not resolve")
        if "timed out" in low:
            raise ProbeError("the connection timed out")
        if "no matching key exchange" in low:
            raise ProbeError("the server shares no key exchange with this client")
        raise ProbeError("the SSH key exchange did not complete")
    name = kex.group(1)
    answer = classify_kex(name)
    software = re.search(r"remote software version (\S+)", out)
    seen = " Server software: %s." % software.group(1) if software else ""
    if answer == "yes":
        note = "The server agreed to %s, a hybrid ML-KEM key exchange.%s" % (name, seen)
    elif answer == "non-standard":
        note = ("The server agreed to %s, a post-quantum exchange that is not ML-KEM. Ask the vendor about "
                "mlkem768x25519-sha256.%s" % (name, seen))
    else:
        note = ("The server agreed to %s although the client preferred post-quantum exchanges first, so the "
                "server does not offer one.%s" % (name, seen))
    return "SSH", name, answer, note


# ------------------------------------------------------------------ output

def probe(target, openssl, ssh, timeout, also_pq_only=False, client=""):
    """Probe one endpoint and return an output row (a dict with the FIELDS keys).
    client names the OpenSSL or OpenSSH build used, such as "OpenSSL 3.5.10"."""
    row = dict.fromkeys(FIELDS, "")
    row["endpoint"] = target.label
    row["observed_at"] = now_utc()
    row["tool_version"] = "pqc_probe %s (%s)" % (TOOL_VERSION, client) if client else "pqc_probe " + TOOL_VERSION
    try:
        if target.kind == "ssh":
            row["protocol"], row["negotiated_key_exchange"], row["post_quantum"], row["note"] = \
                probe_ssh(ssh, target, timeout)
        else:
            row["protocol"], row["negotiated_key_exchange"], row["post_quantum"], row["note"] = \
                probe_tls(openssl, target, timeout, also_pq_only)
    except ProbeError as err:
        row["protocol"] = "SSH" if target.kind == "ssh" else "TLS"
        row["negotiated_key_exchange"] = "none"
        row["post_quantum"] = "error"
        row["note"] = str(err)
    return row


def text_lines(rows):
    header = ["ENDPOINT", "PROTOCOL", "KEY EXCHANGE", "POST-QUANTUM", "NOTE"]
    table = [header] + [[r["endpoint"], r["protocol"], r["negotiated_key_exchange"], r["post_quantum"], r["note"]]
                        for r in rows]
    widths = [max(len(line[i]) for line in table) for i in range(4)]
    return ["  ".join(cell.ljust(widths[i]) for i, cell in enumerate(line[:4])) + "  " + line[4] for line in table]


def read_targets(args):
    items = list(args.endpoints)
    if args.file:
        with open(args.file, encoding="utf-8") as handle:
            for line in handle:
                line = line.split("#", 1)[0].strip()
                if line:
                    items.append(line)
    if not items:
        raise ProbeError("give at least one endpoint, or --file")
    targets = [parse_target(item) for item in items]
    if len(targets) > args.limit:
        raise ProbeError("%d endpoints is more than --limit %d. This tool checks the systems you name, "
                         "one handshake each; it does not scan." % (len(targets), args.limit))
    return targets


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("endpoints", nargs="*", metavar="endpoint", help="host, host:port, tls://host or ssh://host")
    parser.add_argument("--file", help="text file with one endpoint per line; # starts a comment")
    parser.add_argument("--csv", action="store_true", help="print CSV instead of plain text")
    parser.add_argument("--also-pq-only", action="store_true",
                        help="TLS only: when the server picks a classical group, make one more handshake offering "
                             "only post-quantum groups, to tell 'not supported' from 'supported but not preferred'")
    parser.add_argument("--openssl", default="openssl", help="path to an OpenSSL 3.5 or later program")
    parser.add_argument("--ssh", default="ssh", help="path to an OpenSSH 9.9 or later client")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help="seconds per handshake (default 15)")
    parser.add_argument("--delay", type=delay_arg, default=DEFAULT_DELAY,
                        help="seconds between endpoints, at least 1 (default 1)")
    parser.add_argument("--limit", type=limit_arg, default=MAX_ENDPOINTS,
                        help="most endpoints per run, 1 to 25 (default 25)")
    parser.add_argument("--version", action="version", version="pqc_probe " + TOOL_VERSION)
    args = parser.parse_args(argv)

    print(NOTICE, file=sys.stderr)
    try:
        targets = read_targets(args)
    except (ProbeError, OSError) as err:
        print("pqc_probe: %s" % err, file=sys.stderr)
        return 2

    versions = {}
    for kind, check in (("tls", lambda: openssl_info(args.openssl)), ("ssh", lambda: ssh_info(args.ssh))):
        if any(t.kind == kind for t in targets):
            try:
                versions[kind] = check()[1]
            except ProbeError as err:
                print("pqc_probe: %s" % err, file=sys.stderr)
                return 2
    print("pqc_probe %s; %s" % (TOOL_VERSION, "; ".join(versions[k] for k in sorted(versions))), file=sys.stderr)

    rows = []
    for number, target in enumerate(targets):
        if number:
            time.sleep(args.delay)
        rows.append(probe(target, args.openssl, args.ssh, args.timeout, args.also_pq_only, versions[target.kind]))

    if args.csv:
        writer = csv.DictWriter(sys.stdout, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    else:
        print("\n".join(text_lines(rows)))
    return 1 if any(r["post_quantum"] == "error" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
