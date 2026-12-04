#!/usr/bin/env python3
"""Check an inventory of your gear against this repository's vendor data.

    python3 tools/match_inventory.py my-inventory.csv
    python3 tools/match_inventory.py my-inventory.csv --csv > results.csv

Start from templates/inventory-template.csv. Standard library only, Python 3.8 or
later. It reads your inventory and the files in this repository, and sends
nothing anywhere.

Each inventory line gets one answer:

  ready    A PQC feature is generally available at your version and on by default.
  enable   Your version has it, but it has to be turned on.
  update   A software or firmware update adds it.
  replace  This model or version will not get it: the vendor says so, or it is
           end of life or needs newer hardware.
  unknown  Nothing here settles it. Ask the vendor.

Lines are matched by vendor name, then by the part number or model on each line.
For a vendor with part-number data (data/catalog), the part number or model is
looked up as written: case, spaces and punctuation do not matter, and a suffix
after a known part number (a bundle such as FG-60F-BDL-950-12, a region code such
as FWF-70G-A) is set aside. When the text as written is not found, a leading vendor
name ("Check Point 5600") or the vendor's own order prefix (PAN-PA-440) is set
aside and the lookup is tried again. The answer then
comes from part-numbers.csv, refined by the version on the line. Otherwise lines
are matched against the product rows by model, part number and version.

The match is a starting point. Read the linked source before you act: vendors
change PQC support often, and their own documentation wins.
"""

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

VERDICTS = ("ready", "enable", "update", "replace", "unknown")

# Inventory headers, matched without case, spaces or punctuation.
FIELDS = {
    "vendor": ("vendor", "manufacturer", "make"),
    "model": ("modelorseries", "model", "series", "productname", "product"),
    "part": ("partnumber", "part", "sku", "productnumber"),
    "version": ("firmwareorsoftwareversion", "firmwareorosversion", "firmwareversion", "softwareversion",
                "osversion", "firmware", "version"),
    "quantity": ("quantity", "qty", "count"),
    "location": ("location", "site"),
}

# Names people use for a vendor that differ from the registry name.
VENDOR_ALIASES = {
    "hewlettpackardenterprise": ["hpe"], "aruba": ["hpe"], "arubanetworks": ["hpe"], "hpearuba": ["hpe"],
    "hewlettpackard": ["hpe"],
    "vmware": ["broadcom"], "brocade": ["broadcom"], "emulex": ["broadcom"],
    "veritas": ["cohesity", "arctera"], "netbackup": ["cohesity"], "backupexec": ["arctera"],
    "purestorage": ["everpure"], "pure": ["everpure"],
    "emc": ["dell"], "dellemc": ["dell"],
    "meraki": ["cisco"], "splunk": ["cisco"],
    "netscaler": ["citrix"], "venafi": ["cyberark"], "hashicorp": ["hashicorp-vault"],
    "gcp": ["google-cloud"], "google": ["google-cloud", "chrome-chromium"], "chrome": ["chrome-chromium"],
    "amazon": ["aws"], "amazonwebservices": ["aws"],
    "mozilla": ["mozilla-firefox-nss"], "firefox": ["mozilla-firefox-nss"],
    "cradlepoint": ["ericsson-cradlepoint"], "ericsson": ["ericsson-cradlepoint"],
    "symantec": ["symantec-enterprise"], "zerto": ["zerto-hpe"], "quest": ["quest-software"],
    "trendai": ["trend-micro"], "java": ["openjdk", "oracle"],
}

STOP = {"and", "or", "the", "of", "for", "with", "series", "model", "models", "all", "on", "in", "to", "an", "by",
        "only", "incl", "including", "edition", "version", "versions", "platform", "appliance", "appliances",
        "software", "hardware", "firmware", "os", "system", "systems", "server", "servers", "device", "devices",
        "legacy", "later", "earlier", "than", "from", "before", "after", "new", "line", "lines", "gen"}


def squash(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def tokens(text):
    """Words and model numbers; FG-60E gives fg, 60e and fg60e."""
    out = set()
    for chunk in re.findall(r"[a-z0-9]+(?:[-_/.][a-z0-9]+)*", text.lower()):
        parts = [p for p in re.split(r"[-_/.]", chunk) if p]
        out.update(parts)
        if len(parts) > 1 and not all(p.isdigit() for p in parts):
            out.add("".join(parts))
    return {t for t in out if t not in STOP and (len(t) > 1 or t.isdigit())}


def is_model_number(token):
    has_digit = any(c.isdigit() for c in token)
    return has_digit and (any(c.isalpha() for c in token) or len(token) >= 3)


def version_tuple(text):
    """The first dotted number, or a lone number of two or more digits that is not a year. Check Point's R82
    reads as 82, which compares equal to 82.0."""
    for m in re.finditer(r"\d+(?:\.\d+)*", text or ""):
        parts = tuple(int(x) for x in m.group(0).split("."))
        if len(parts) > 1 or (len(m.group(0)) >= 2 and not 1990 <= parts[0] <= 2100):
            return parts
    return None


def padded(a, b):
    """Two version tuples padded with zeros to one length, so 82 and 82.0 compare equal."""
    n = max(len(a), len(b))
    return a + (0,) * (n - len(a)), b + (0,) * (n - len(b))


def hotfix_take(text):
    """The Jumbo Hotfix take a version names ("R82 JHF Take 41", "R82 with Jumbo Hotfix Take 41"), or None."""
    m = re.search(r"(?i)\btake\s*(\d+)|\bjhfa?\s*t?(\d+)\b", text or "")
    return int(m.group(1) or m.group(2)) if m else None


def at_or_past(have, need):
    """True or False when both versions read as numbers on the same scale, else None.
    With several versions listed (one per branch, or per feature), use the one on
    your branch, or else the highest."""
    h = version_tuple(have)
    if not h:
        return None
    # Windows update numbers and release names (KB5067036, 24H2) are not versions to compare.
    listed = [version_tuple(part) for part in re.split(r"[;/,]| and | or ", need or "")
              if not re.search(r"\bKB\d+|\b\d{2}H[12]\b", part)]
    listed = [n for n in listed if n and abs(h[0] - n[0]) <= 50]
    if not listed:
        return None
    branch = [n for n in listed if padded(n[:2], h[:2])[0] == padded(n[:2], h[:2])[1]]
    floor = min(branch) if branch else max(listed)
    mine, need_floor = padded(h, floor)
    if mine != need_floor:
        return mine > need_floor
    # The same release: a hotfix take the answer asks for has to be installed too.
    take = hotfix_take(need)
    return take is None or (hotfix_take(have) or 0) >= take


def version_prefixes(version):
    t = version_tuple(version)
    return [".".join(map(str, t[:i])) for i in range(len(t), 1, -1)] if t else []


def read_inventory(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = next(reader, [])
        where = {}
        for i, name in enumerate(header):
            key = squash(name)
            for field, names in FIELDS.items():
                if key in names and field not in where:
                    where[field] = i
        if "vendor" not in where or "model" not in where:
            raise SystemExit("%s: needs at least the Vendor and Model or series columns "
                             "(see templates/inventory-template.csv)" % path)
        for number, values in enumerate(reader, 2):
            line = {f: (values[i].strip() if i < len(values) else "") for f, i in where.items()}
            for f in FIELDS:
                line.setdefault(f, "")
            if line["vendor"] or line["model"] or line["part"]:
                yield number, line


def find_vendors(name, registry):
    key = squash(name)
    if not key:
        return []
    if key in VENDOR_ALIASES:
        return [s for s in VENDOR_ALIASES[key] if s in registry]
    exact = [s for s, e in registry.items() if key in (squash(e["vendor"]), squash(s))]
    if exact:
        return exact
    return [s for s, e in registry.items() if len(key) >= 3 and (
        squash(e["vendor"]).startswith(key) or (len(squash(e["vendor"])) >= 3 and key.startswith(squash(e["vendor"]))))]


def score(line, row):
    """How well a row fits the line, and whether a model, part number or version named it.
    A row that names only other models scores nothing."""
    points, specific = 0, False
    row_models = row["model_or_series"] + " " + row["hardware_generation"] + " " + row["part_number"]
    model_tokens, line_tokens = tokens(row_models), tokens(row["product_line"])
    part = squash(line["part"])
    if len(part) >= 4 and part in squash(row["part_number"] + " " + row["model_or_series"]):
        points, specific = points + 100, True
    for t in tokens(line["model"]) | tokens(line["part"]):
        strong = is_model_number(t)
        if t in model_tokens:
            points += 10 if strong else 3
            specific = specific or strong
        elif t in line_tokens:
            points += 6 if strong else 3
            specific = specific or strong
        elif strong and len(t) >= 3 and any(m.endswith(t) or m.startswith(t)
                                             for m in model_tokens if is_model_number(m)):
            points, specific = points + 5, True
    for prefix in version_prefixes(line["version"]) if points else ():
        if re.search(r"(?<![\d.])%s(?![\d])" % re.escape(prefix), row_models):
            points, specific = points + 8, True
            break
    # A line that names the row's whole product line prefers that row to one picked by version alone;
    # the fuller the name (with its words in brackets, or exactly as written), the stronger the preference.
    words = tokens(line["model"]) | tokens(line["part"])
    for name in (row["product_line"], re.sub(r"\([^)]*\)", " ", row["product_line"])):
        own_line = tokens(name)
        if points and own_line and own_line <= words:
            points += (6 if name == row["product_line"] else 4) * len(own_line) + (
                squash(row["product_line"]) == squash(line["model"]))
            break
    asked = {t for t in tokens(line["model"]) | tokens(line["part"]) if is_model_number(t)}
    named = {t for t in model_tokens if is_model_number(t)}
    if asked and not specific and named:
        return 0, False
    # A different number in the same family (Gen10 against Gen12, EX4600 against EX4300) rules the row out.
    for t in asked - named:
        family = re.match(r"[a-z]{2,}(?=\d)", t)
        if family and any(n != t and re.match(family.group(0) + r"\d", n) for n in named):
            return 0, False
    return points, specific


def row_verdict(row, version, pqc_lines=frozenset()):
    """Verdict and reason for one row at the inventory's version. Only an ML-KEM row can be ready.
    pqc_lines holds the vendor's product lines that ship a PQC feature."""
    verdict, why = feature_verdict(row, version, pqc_lines)
    # A none-found row's key exchange describes the old version, not the release that has PQC.
    if verdict not in ("ready", "enable", "update") or row["availability"] == "none-found":
        return verdict, why
    if row["pqc_key_exchange"] == "non-standard-pqc":
        return "unknown", "Its post-quantum key exchange is not ML-KEM. Ask whether an update moves it to ML-KEM."
    if row["pqc_key_exchange"] == "no":
        if verdict == "ready":
            return "unknown", "Its key exchange is classical, so it is not post-quantum ready. Check the vendor page."
        return verdict, why + " Its key exchange stays classical."
    return verdict, why


def feature_verdict(row, version, pqc_lines=frozenset()):
    """Verdict and reason for the row's PQC feature, before the key-exchange test."""
    path = row["upgrade_path"]
    needed = "" if row["min_version"].lower() in ("", "unknown", "n/a") else row["min_version"]
    if row["availability"] == "not-supported" or path in build.NO_UPGRADE:
        if path in build.NO_UPGRADE:
            return "replace", build.label(build.UPGRADE_PATH, path) + "."
        if path in ("software-update", "firmware-update"):
            return "update", "Not supported at this version; a newer release has it."
        return "unknown", "Not supported, and no upgrade path is announced."
    if row["feature_area"] == "crypto-inventory":
        return "unknown", "Detection tooling: it finds old cryptography but adds no PQC itself."
    if row["availability"] in ("preview", "announced"):
        when = " (%s)" % build.display_date(row["announced_date"]) if row["announced_date"] else ""
        return "unknown", "%s%s, not generally available." % (build.label(build.AVAILABILITY, row["availability"]), when)
    if row["availability"] == "none-found" and path in ("software-update", "firmware-update") \
            and row["product_line"] in pqc_lines:
        return "update", "This version has no PQC; a newer release of this product has it."
    if row["availability"] != "ga":
        return "unknown", "Nothing public found."
    switch = row["default_state"] == "opt-in" or path == "enable-setting"
    state = at_or_past(version, needed)
    if state is False:
        return "update", "Needs %s or later; you have %s." % (needed, version)
    if state is True:
        if switch:
            return "enable", "In your version; it has to be turned on."
        if row["default_state"] == "on":
            return "ready", "In your version, on by default."
        if row["default_state"] == "n/a":
            return "ready", "In your version; nothing to switch on."
        return "enable", "In your version; whether it is on by default is not stated, so check the setting."
    if needed:
        hint = "your version is not in the inventory" if not version else "compare it with your version (%s)" % version
        return ("enable" if switch and path == "enable-setting" else "update",
                "Needs %s or later; %s." % (needed, hint))
    if switch:
        return "enable", "Available; it has to be turned on."
    if row["default_state"] == "on":
        return "ready", "Available and on by default."
    if row["default_state"] == "n/a":
        return "ready", "Available; nothing to switch on."
    if path in ("software-update", "firmware-update"):
        return "update", "A software or firmware update adds it."
    return "unknown", "Available, but how to get it is not stated."


def without_vendor(name, vendor):
    """name without the vendor's own leading words ("IBM FlashSystem 9500" is FlashSystem 9500), or "" when it
    does not start with them or nothing with a digit is left."""
    words, lead = name.split(), vendor.split()
    k = 0
    while k < min(len(words) - 1, len(lead)) and build.part_key(words[k]) == build.part_key(lead[k]):
        k += 1
    rest = " ".join(words[k:])
    return rest if k and any(c.isdigit() for c in rest) else ""


def part_index(catalog):
    """For each vendor with a catalog: every way it writes a part number or model, folded, to catalog rows.
    An exact part number comes first; a model or model name points at the model's own rows."""
    index = {}
    for slug, rows in catalog.items():
        exact, named = {}, {}
        for row in rows:
            exact.setdefault(build.part_key(row["part_number"]), []).append(row)
            # A bare number as another name ("1240" for the Secure Firewall 1240) would also match other
            # products' numbers, so only model codes and names count.
            aliases = [a for a in build.split_list(row["aliases"]) if not build.part_key(a).isdigit()]
            for name in [row["model"], row["model_name"]] + aliases:
                named.setdefault(build.part_key(name), []).append(row)
                bare = without_vendor(name, row["vendor"])
                if bare:
                    # "FlashSystem 9500" as an inventory writes IBM FlashSystem 9500.
                    named.setdefault(build.part_key(bare), []).append(row)
        # A name with a closing note ("IBM FlashSystem 5035 (model 3N2)") is also found without it, when no
        # other name is written that way and the models it covers are one family.
        loose = {}
        for row in rows:
            for name in [row["model_name"]] + build.split_list(row["aliases"]):
                bare = re.sub(r"\s*\([^)]*\)\s*$", "", name)
                if bare != name:
                    for text in (bare, without_vendor(bare, row["vendor"])):
                        if build.part_key(text):
                            loose.setdefault(build.part_key(text), []).append(row)
        for key, found in loose.items():
            if key not in named and len({r["model_family"] for r in found}) == 1:
                named[key] = found
        # The vendor's own order prefixes: a part number whose first word, set aside, leaves a model code of
        # the same catalog (PAN in PAN-PA-440).
        models = set(named)
        prefixes = set()
        for row in rows:
            words = [w for w in re.split(r"[^A-Za-z0-9]+", row["part_number"]) if w]
            if len(words) > 1 and build.part_key("".join(words[1:])) in models:
                prefixes.add(build.part_key(words[0]))
        index[slug] = (exact, named, prefixes)
    return index


def find_part(text, slug, vendor_name, index):
    """The catalog row for a part number or model as an inventory writes it, how it matched, and any suffix
    that was set aside. None when nothing in the vendor's catalog fits."""
    exact, named, prefixes = index[slug]

    def lookup(key):
        if exact.get(key):
            return exact[key][0]
        rows = named.get(key)
        if rows:
            own = [r for r in rows if build.part_key(r["part_number"]) == key or r["kind"] == "model"]
            return (own or [r for r in rows if build.part_key(r["part_number"]) == build.part_key(r["model"])]
                    or rows)[0]
        return None

    text = (text or "").strip()
    words = [w for w in re.split(r"[^A-Za-z0-9]+", text) if w]
    # The text as written first (F5's own part numbers start F5-), then without a leading vendor name of one
    # or more words, then without the vendor's order prefix.
    tries = [words]
    vendor_key = build.part_key(vendor_name)
    for k in range(1, min(len(words), 4)):
        lead = build.part_key("".join(words[:k]))
        if lead == vendor_key or (k > 1 and len(lead) >= 6 and vendor_key.startswith(lead)):
            tries.append(words[k:])
    for w in list(tries):
        if len(w) > 1 and build.part_key(w[0]) in prefixes:
            tries.append(w[1:])
    best = None
    for words in tries:
        for n in range(len(words), 0, -1):
            key = build.part_key("".join(words[:n]))
            # A shorter piece needs a digit to count as a model code; the whole text can be a name (nShield Edge).
            if len(key) < 3 or (n < len(words) and not any(c.isdigit() for c in key)):
                continue
            row = lookup(key)
            if row:
                # PAN-PA-415-5G is the PA-415-5G under its order prefix, not the PA-415 with -5G set aside: the
                # match that sets aside the fewest words wins.
                if best is None or len(words) - n < len(best[2]) - best[3]:
                    best = (row, key, words, n)
                break
    if best is None:
        return None
    row, key, words, n = best
    if key == build.part_key(row["part_number"]):
        how = "the part number"
    elif key == build.part_key(row["model"]):
        how = "the model code"
    elif key == build.part_key(row["model_name"]):
        how = "the model name"
    else:
        how = "another name for the model"
    rest = "-".join(words[n:]).upper()
    return row, "by %s%s" % (how, ", with the suffix -%s set aside" % rest if rest else "")


def part_match(line, slugs, registry, catalog, answers, index):
    """The answer for a line whose part number or model is in a vendor's catalog, or None."""
    for slug in slugs:
        if slug not in catalog:
            continue
        for text in (line["part"], line["model"]):
            found = find_part(text, slug, registry[slug]["vendor"], index)
            if not found:
                continue
            row, how = found
            a = answers[(slug, row["part_number"])]
            verdict, why = a["Answer"], a["Why"]
            feature = a.get("_feature")
            if verdict == "update" and line["version"]:
                state = at_or_past(line["version"], a["PQC release"])
                if state is True:
                    on = feature and feature["default_state"] == "on"
                    verdict = "ready" if on else "enable"
                    why = "Your version (%s) has the ML-KEM key exchange for %s that this model gets from %s." % (
                        line["version"], build.label(build.FEATURE_AREA, feature["feature_area"]) if feature
                        else "it", a["PQC release"])
                    why += {"on": " It is on by default.", "opt-in": " It is opt-in: turn it on."}.get(
                        feature["default_state"] if feature else "", " Check that it is turned on.")
                elif state is False:
                    why = "Needs %s or later; you have %s. %s" % (a["PQC release"], line["version"], why)
            return {"verdict": verdict, "why": why, "row": None, "part": a, "matched": row["part_number"],
                    "how": how, "slug": slug, "also": a["Limits"]}
    return None


def describe(row):
    what = build.label(build.FEATURE_AREA, row["feature_area"])
    algorithms = build.algorithm_text(row)
    return what + (" (%s)" % algorithms if algorithms else "")


def match(line, registry, data, parts=None):
    slugs = find_vendors(line["vendor"], registry)
    if not slugs:
        return {"verdict": "unknown", "why": "This vendor is not in the data yet. Ask the vendor; CONTRIBUTING.md "
                "explains how to add it.", "row": None, "slug": "", "also": ""}
    if parts:
        found = part_match(line, slugs, registry, *parts)
        if found:
            return found
    scored = [(score(line, r), slug, r) for slug in slugs for r in data.get(slug, [])]
    best = max((p for (p, _), _, _ in scored), default=0)
    if best < 3:
        return {"verdict": "unknown", "why": "No product row matches this model. Check the vendor page.",
                "row": None, "slug": slugs[0], "also": ""}
    top = [(sp, slug, r) for (p, sp), slug, r in scored if p == best]
    pqc_lines = frozenset(r["product_line"] for slug in slugs for r in build.shipping_rows(data.get(slug, [])))
    shipping = [(slug, r) for sp, slug, r in top if r in build.shipping_rows([r])]
    blocked = [(slug, r) for sp, slug, r in top if r in build.no_upgrade_rows([r])]
    others = [(slug, r) for sp, slug, r in top if (slug, r) not in shipping and (slug, r) not in blocked]
    order = {v: i for i, v in enumerate(VERDICTS)}
    if shipping:
        # Prefer rows with a post-quantum key exchange, then the furthest-along verdict.
        # A row with a stated first version is more specific than one without.
        ranked = sorted(shipping, key=lambda sr: (sr[1]["pqc_key_exchange"] != "yes",
                                                  version_tuple(sr[1]["min_version"]) is None,
                                                  order[row_verdict(sr[1], line["version"], pqc_lines)[0]]))
        slug, row = ranked[0]
        rest = [r for _, r in ranked[1:]] + [r for _, r in others]
    else:
        pool = blocked or others
        slug, row = sorted(pool, key=lambda sr: order[row_verdict(sr[1], line["version"], pqc_lines)[0]])[0]
        rest = [r for _, r in pool if r is not row]
    verdict, why = row_verdict(row, line["version"], pqc_lines)
    also = []
    for r in rest:
        v, _ = row_verdict(r, line["version"], pqc_lines)
        note = "%s: %s" % (describe(r), v)
        if note not in also and describe(r) != describe(row):
            also.append(note)
    if shipping and blocked:
        also.append("some versions or configurations can't be upgraded (see the vendor page)")
    return {"verdict": verdict, "why": why, "row": row, "slug": slug, "also": "; ".join(also[:4])}


def source(row):
    return row["source_url"] or row["kb_url"] or row["announcement_url"] if row else ""


def sources(m):
    """Every link behind a match: the product row's, or a part number's catalog, release and PQC sources."""
    if m.get("part"):
        a = m["part"]
        return build.unique([a["PQC source"], a["Release source"], a["Catalog source"]])
    return [source(m["row"])] if m["row"] and source(m["row"]) else []


def matched_text(m):
    if m.get("part"):
        a = m["part"]
        return "%s (%s, %s), matched %s" % (m["matched"], a["Model name"] or a["Model"], a["Model family"] or
                                            a["Product line"], m["how"])
    return build.short_name(m["row"]) if m["row"] else ""


def vendor_page(m):
    if not m["slug"]:
        return ""
    return "vendors/%s%s.md" % (m["slug"], "-part-numbers" if m.get("part") else "")


def lifecycle_note(a):
    """Where a part's end-of-support date would be: a public page that states none, or a gated one."""
    if a["Lifecycle access"] == build.label(build.SOURCE_ACCESS, "public"):
        return "not stated on %s" % a["Lifecycle source"]
    return "behind a %s (%s)" % (a["Lifecycle access"].lower(), a["Lifecycle source"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("inventory", help="your inventory CSV, in the columns of templates/inventory-template.csv")
    parser.add_argument("--csv", action="store_true", help="print the results as CSV instead of text")
    args = parser.parse_args(argv)
    registry, data, problems = build.load_all()
    catalog, releases = build.load_parts(registry, data, problems)
    if problems:
        raise SystemExit("the vendor data does not validate; run: python3 tools/build.py validate")
    answers = {}
    slugs = {e["vendor"]: s for s, e in registry.items()}
    for a in build.part_answers(registry, data, catalog, releases):
        answers[(slugs[a["Vendor"]], a["Part number"])] = a
    parts = (catalog, answers, part_index(catalog))
    results = []
    for number, line in read_inventory(args.inventory):
        m = match(line, registry, data, parts)
        results.append((number, line, m))
    if args.csv:
        out = csv.writer(sys.stdout, lineterminator="\n")
        out.writerow(["Line", "Vendor", "Model or series", "Part number", "Firmware or software version", "Quantity",
                      "Location", "Answer", "Why", "Matched", "Feature", "What to do", "PQC release",
                      "Newest release", "End of support", "Claim check", "Also on this product", "Sources",
                      "Vendor page"])
        for number, line, m in results:
            row, a = m["row"], m.get("part")
            out.writerow([number, line["vendor"], line["model"], line["part"], line["version"], line["quantity"],
                          line["location"], m["verdict"], m["why"], matched_text(m),
                          a["PQC feature"] if a else (describe(row) if row else ""),
                          a["What to do"] if a else (row["customer_action"] if row else ""),
                          a["PQC release"] if a else "", a["Newest release"] if a else "",
                          (a["End of support"] or (a["Lifecycle access"] and lifecycle_note(a))) if a else "",
                          row["claim_check"] if row else "", m["also"], " ".join(sources(m)), vendor_page(m)])
    else:
        for number, line, m in results:
            row, a = m["row"], m.get("part")
            what = " ".join(v for v in (line["vendor"], line["model"], line["part"], line["version"]) if v)
            extra = ", ".join(v for v in (("x" + line["quantity"]) if line["quantity"] else "", line["location"]) if v)
            print("Line %d: %s%s" % (number, what, " (%s)" % extra if extra else ""))
            print("  %s. %s" % (m["verdict"].upper(), m["why"]))
            if a:
                print("  Matched part number: %s." % matched_text(m))
                if a["PQC feature"]:
                    print("  Feature: %s." % a["PQC feature"])
                print("  What to do: " + a["What to do"])
                if a["Newest release"]:
                    print("  Newest release for this model: " + a["Newest release"])
                if a["End of support"]:
                    print("  End of support: " + a["End of support"])
                elif a["Lifecycle access"] and a["Lifecycle source"]:
                    print("  End of support: " + lifecycle_note(a))
                if m["also"]:
                    print("  Limits on this model: " + m["also"])
            elif row:
                print("  Matched: %s, %s." % (build.short_name(row), describe(row)))
                print("  What to do: " + row["customer_action"])
                if row["claim_check"]:
                    print("  Claim check: " + row["claim_check"])
            if m["also"] and not a:
                print("  Also on this product: " + m["also"] + ".")
            for url in sources(m):
                print("  Source: " + url)
            if m["slug"]:
                print("  Vendor page: " + vendor_page(m))
            print()
        lines = Counter(m["verdict"] for _, _, m in results)
        units = Counter()
        for _, line, m in results:
            units[m["verdict"]] += int(line["quantity"]) if line["quantity"].isdigit() else 1
        print("Lines: " + ", ".join("%s %d" % (v, lines[v]) for v in VERDICTS if lines[v]))
        print("Units: " + ", ".join("%s %d" % (v, units[v]) for v in VERDICTS if units[v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
