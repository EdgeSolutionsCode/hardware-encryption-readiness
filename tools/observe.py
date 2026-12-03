#!/usr/bin/env python3
"""Probe the vendor endpoints listed in data/observed-endpoints.csv and record what they negotiate.

    python3 tools/observe.py --dry-run             list the endpoints; connect to nothing
    python3 tools/observe.py                       one handshake per endpoint, appended to data/observed.csv
    python3 tools/observe.py --vendor Cloudflare   only that vendor's endpoints

For maintainers. It uses tools/pqc_probe.py, so it needs OpenSSL 3.5 or later and
OpenSSH 9.9 or later (--openssl and --ssh take paths). Every endpoint is a public
service named in a vendor row, and each gets one TLS handshake or one SSH key
exchange, the same as a browser or an SSH client visiting it. At most 25 endpoints per
run. An endpoint that fails to connect is reported and not recorded. Observations are added to the file,
never replaced; the build shows the latest one for each endpoint.

After a run: python3 tools/build.py build
"""

import argparse
import sys
import time
from collections import OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import pqc_probe  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="list the endpoints and connect to nothing")
    parser.add_argument("--vendor", action="append", help="only this vendor (as named in data/registry.csv); repeatable")
    parser.add_argument("--openssl", default="openssl")
    parser.add_argument("--ssh", default="ssh")
    parser.add_argument("--timeout", type=int, default=pqc_probe.DEFAULT_TIMEOUT)
    parser.add_argument("--delay", type=pqc_probe.delay_arg, default=2.0,
                        help="seconds between endpoints, at least 1 (default 2)")
    args = parser.parse_args(argv)

    registry, data, problems = build.load_all()
    if problems:
        print("\n".join(problems.items))
        print("fix the problems above first")
        return 1
    _, header, raw = build.read_csv(build.OBSERVED_ENDPOINTS)
    wanted = OrderedDict()
    for _, values in raw:
        entry = dict(zip(header, values))
        if not args.vendor or entry["vendor"] in args.vendor:
            wanted.setdefault((entry["vendor"], entry["endpoint"]), entry["terminated_by"])
    if not wanted:
        print("no endpoints to probe")
        return 1
    if len(wanted) > pqc_probe.MAX_ENDPOINTS:
        print("%d endpoints is more than %d. Use --vendor to probe part of the list; this tool does not scan."
              % (len(wanted), pqc_probe.MAX_ENDPOINTS))
        return 2
    try:
        targets = {key: pqc_probe.parse_target(key[1]) for key in wanted}
    except pqc_probe.ProbeError as err:
        print("observe: %s" % err)
        return 2
    for vendor, endpoint in wanted:
        print("%-22s %s" % (vendor, endpoint))
    if args.dry_run:
        return 0

    print(pqc_probe.NOTICE, file=sys.stderr)
    clients = {}
    for kind, check in (("tls", lambda: pqc_probe.openssl_info(args.openssl)), ("ssh", lambda: pqc_probe.ssh_info(args.ssh))):
        if any(t.kind == kind for t in targets.values()):
            try:
                clients[kind] = check()[1]
            except pqc_probe.ProbeError as err:
                print("observe: %s" % err, file=sys.stderr)
                return 2

    recorded, failed, shown = [], 0, []
    for number, (vendor, endpoint) in enumerate(wanted):
        if number:
            time.sleep(args.delay)
        target = targets[(vendor, endpoint)]
        row = pqc_probe.probe(target, args.openssl, args.ssh, args.timeout, False, clients[target.kind])
        if row["post_quantum"] == "error":
            failed += 1
            print("NOT RECORDED %s %s: %s" % (vendor, endpoint, row["note"]))
            continue
        print("%-22s %-34s %-9s %-24s %s" % (vendor, endpoint, row["protocol"], row["negotiated_key_exchange"],
                                             row["post_quantum"]))
        shown.append(row)
        recorded.append(OrderedDict(
            [("vendor", vendor), ("endpoint", endpoint), ("terminated_by", wanted[(vendor, endpoint)])]
            + [(c, row[c]) for c in build.OBSERVED_COLUMNS if c not in ("vendor", "endpoint", "terminated_by")]))

    existing = []
    if build.OBSERVED_CSV.exists():
        _, old_header, old_raw = build.read_csv(build.OBSERVED_CSV)
        if old_header == build.OBSERVED_COLUMNS:
            existing = [OrderedDict(zip(old_header, v)) for _, v in old_raw]
    build.OBSERVED_CSV.write_text(build.csv_text(build.OBSERVED_COLUMNS, existing + recorded), encoding="utf-8")
    print("\nThe probe's own lines, with notes:")
    print("\n".join(pqc_probe.text_lines(shown)))
    print("recorded %d, not recorded %d. Now run: python3 tools/build.py build" % (len(recorded), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
