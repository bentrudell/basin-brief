"""Tally new Alberta well licences from the AER's ST1 daily lists.

Usage:
    python scripts/aer_licences.py WELLSMON.TXT WELLSTUE.TXT ... [--out data/licences.tsv]

Daily files: https://www.aer.ca/data-and-performance-reports/statistical-reports/st1
Each licence in the list is a five-line record:

    WELL NAME               LICENCE NUMBER   MINERAL RIGHTS   GROUND ELEVATION
    UNIQUE IDENTIFIER       SURFACE CO-ORDS  AER FIELD CENTRE PROJECTED DEPTH
    AER CLASSIFICATION      FIELD                             TERMINATING ZONE
    DRILLING OPERATION      WELL PURPOSE     WELL TYPE        SUBSTANCE
    LICENSEE                                                  SURFACE LOCATION

Only brand-new licences are counted (well purpose NEW, a real drilling
operation). Amendments and cancellations at the end of each file are skipped.
"""
import argparse
import collections
import re
import sys

HEAD = re.compile(r"^\s{4}(\S.*?)\s{2,}(\d{7})\s{3}")
OPS = {"HORIZONTAL", "VERTICAL", "DIRECTIONAL", "SLANT"}

# Terminating zones grouped into the plays the newsletter reports on.
PLAYS = {
    "MCMURRAY FM": "Oil sands (McMurray + Wabiskaw)",
    "WABISKAW MBR": "Oil sands (McMurray + Wabiskaw)",
    "CLEARWATER FM": "Clearwater",
    "MONTNEY FM": "Montney",
    "DUVERNAY FM": "Duvernay",
    "WASECA MBR": "Waseca",
    "CARDIUM FM": "Cardium",
    "CHARLIE LAKE FM": "Charlie Lake",
}


def parse(text, day=""):
    lines = text.splitlines()
    for i in range(len(lines) - 4):
        m = HEAD.match(lines[i])
        if not m:
            continue
        l3, l4, l5 = lines[i + 2], lines[i + 3], lines[i + 4]
        rec = {
            "day": day,
            "licence": m.group(2),
            "well": m.group(1).strip(),
            "classification": l3[4:41].strip(),
            "field": l3[41:68].strip(),
            "zone": l3[68:].strip(),
            "operation": l4[4:41].strip(),
            "purpose": l4[41:51].strip(),
            "type": l4[51:72].strip(),
            "substance": l4[72:].strip(),
            "licensee": l5[4:72].strip(),
        }
        if rec["purpose"] == "NEW" and rec["operation"] in OPS:
            yield rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", help="write all new licences to this TSV")
    a = ap.parse_args(argv)

    rows = []
    for f in a.files:
        with open(f, encoding="latin-1") as fh:
            rows += list(parse(fh.read(), day=f))

    plays = collections.Counter(PLAYS.get(r["zone"], "Everything else") for r in rows)
    cores = sum(r["type"] == "OIL SAND EVALUATION" for r in rows)
    print(f"New licences: {len(rows)}  (oil sands core holes: {cores})\n")
    print("By play:")
    for p, n in plays.most_common():
        print(f"  {p:<34}{n:>5}")
    print("\nTop licensees:")
    for p, n in collections.Counter(r["licensee"] for r in rows).most_common(10):
        print(f"  {p:<40}{n:>5}")

    if a.out:
        cols = list(rows[0]) if rows else []
        with open(a.out, "w") as fh:
            fh.write("\t".join(cols) + "\n")
            for r in rows:
                fh.write("\t".join(r[c] for c in cols) + "\n")
        print(f"\nWrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    sys.exit(main())
