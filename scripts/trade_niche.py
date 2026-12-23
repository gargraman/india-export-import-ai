#!/usr/bin/env python3
"""
trade_niche.py — score export and import niches for an Indian trader from Comtrade HS-4 pulls (stdlib only).

Feed it the CSVs written by comtrade_pull.py (same --dir), for two years (base, latest):
    in_x_world.csv   India exports to World          (--reporter 699 --partner 0   --flow X)
    in_m_world.csv   India imports from World        (--reporter 699 --partner 0   --flow M)
    in_m_china.csv   India imports from China        (--reporter 699 --partner 156 --flow M)
    eu_m_world.csv   EU-27 imports from World        (--reporter 97  --partner 0   --flow M)
    eu_m_india.csv   EU-27 imports from India        (--reporter 97  --partner 699 --flow M)
    eu_m_china.csv   EU-27 imports from China        (--reporter 97  --partner 156 --flow M)
    eu_x_india.csv   EU-27 exports to India          (--reporter 97  --partner 699 --flow X)

USAGE
    python3 scripts/trade_niche.py --dir DATA --base 2022 --latest 2025 --hs-ref ~/.cache/comtrade/HS.json --out report.md
    python3 scripts/trade_niche.py ... --top 25 --csv metrics.csv

METHOD (screening, not advice)
  Export "untapped EU" gap = India_world_exports × (India's overall EU ratio) − EU imports from India, i.e. how much
  more India would sell to the EU if this product went to the EU in the same proportion as India's exports overall.
  Niche list = mid-size EU market, growing, India share low, India already a credible global exporter.
  Import niches = mid-size, fast-growing Indian import lines; shows China concentration and the EU's share (FTA tilt).
  Excludes fuels (27), gold/precious-metal bullion and rough diamonds, arms (93), and EU-FTA-excluded agri lines.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
from collections import defaultdict

EXCL_ALWAYS = ("25", "26", "27", "88", "89", "93", "97", "98", "99")   # minerals/ores, fuels, aircraft, ships, arms
EXCL_CODES = {"7108", "7110", "7106", "7102", "7112", "7118",            # bullion, rough diamonds, coins
              "7201", "7202", "7203", "7204", "7401", "7402", "7403", "7404", "7601", "7602", "7801", "7901",
              "8411", "8401", "8703", "8704", "8541", "8542"}           # primary metals; big-ticket OEM goods
MIN_BASE = 5e6   # growth is only shown/ranked when the base-year value is at least this

# Why a line may be hard to sell in the EU even with zero duty (→ skill DESTINATION_MARKETS §3 / INDIA_EU_FTA §6)
FLAGS = [
    (("01", "02", "04", "05", "16", "2301"), "SPS: EU-listed establishment/approval needed"),
    (("72", "73", "76", "2523", "2808", "2814", "2834", "3102", "3105", "2804"), "CBAM"),
    (("0901", "18", "4001", "4011", "4012", "4013", "44", "47", "48", "9403", "4104", "4105", "4106", "4107",
      "1511", "1201", "2304"), "EUDR"),
    (("24",), "Excise/tobacco rules"),
    (("3004", "3002", "9018", "9021", "9022"), "EU GMP/MDR approval"),
]


def flag(hs):
    return "; ".join(t for pre, t in FLAGS if hs.startswith(pre)) or ""
EU_FTA_EXCLUDED = {"1006", "1001", "1701", "1702", "0201", "0202", "0207", "0402", "0409", "0803", "2207"}


def load(dirp: pathlib.Path, name: str) -> dict:
    out = defaultdict(dict)
    f = dirp / name
    if not f.exists():
        return out
    with open(f) as fh:
        for r in csv.DictReader(fh):
            out[r["hs"]][r["period"]] = float(r["value_usd"])
    return out


def g(d, hs, y):
    return d.get(hs, {}).get(y, 0.0)


def growth(a, b):
    return (b / a - 1) if a >= MIN_BASE else None


def fm(v):
    return f"{v / 1e6:,.0f}"


def fp(v):
    return "—" if v is None else f"{v * 100:+.0f}%"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--latest", required=True)
    ap.add_argument("--hs-ref", required=True)
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--out", required=True)
    ap.add_argument("--csv")
    a = ap.parse_args(argv)
    d = pathlib.Path(a.dir)
    B, L = a.base, a.latest
    desc = {x["id"]: x["text"].split(" - ", 1)[-1] for x in json.load(open(a.hs_ref))["results"]}
    short = lambda hs: (desc.get(hs, "")[:70] + ("…" if len(desc.get(hs, "")) > 70 else ""))

    inx, inm, inmc = load(d, "in_x_world.csv"), load(d, "in_m_world.csv"), load(d, "in_m_china.csv")
    euw, eui, euc, eux = (load(d, n) for n in ("eu_m_world.csv", "eu_m_india.csv", "eu_m_china.csv", "eu_x_india.csv"))

    def ok(hs):
        return not hs.startswith(EXCL_ALWAYS) and hs not in EXCL_CODES

    tot_inx = sum(g(inx, h, L) for h in inx if ok(h))
    tot_eui = sum(g(eui, h, L) for h in eui if ok(h))
    eu_ratio = tot_eui / tot_inx if tot_inx else 0

    rows = []
    for hs in sorted(set(inx) | set(euw) | set(inm)):
        if not ok(hs):
            continue
        r = dict(hs=hs, desc=short(hs),
                 in_x=g(inx, hs, L), in_x_g=growth(g(inx, hs, B), g(inx, hs, L)),
                 eu_m=g(euw, hs, L), eu_m_g=growth(g(euw, hs, B), g(euw, hs, L)),
                 eu_in=g(eui, hs, L), eu_in_g=growth(g(eui, hs, B), g(eui, hs, L)),
                 eu_cn=g(euc, hs, L),
                 in_m=g(inm, hs, L), in_m_g=growth(g(inm, hs, B), g(inm, hs, L)),
                 in_m_cn=g(inmc, hs, L), eu_to_in=g(eux, hs, L),
                 eu_fta_excluded=hs in EU_FTA_EXCLUDED, flag=flag(hs))
        r["in_share_eu"] = r["eu_in"] / r["eu_m"] if r["eu_m"] else 0
        r["cn_share_eu"] = r["eu_cn"] / r["eu_m"] if r["eu_m"] else 0
        r["gap"] = max(0.0, r["in_x"] * eu_ratio - r["eu_in"])
        r["cn_share_in_m"] = r["in_m_cn"] / r["in_m"] if r["in_m"] else 0
        r["eu_share_in_m"] = min(1.0, r["eu_to_in"] / r["in_m"]) if r["in_m"] else 0
        rows.append(r)

    md = [f"# Trade niche screen — India (HS-4, {B} → {L})",
          "",
          f"Source: UN Comtrade public API (India data from DGCI&S; EU-27 = extra-EU trade). USD million. "
          f"India's overall EU ratio (EU imports from India ÷ India world exports, excl. fuels/bullion) = **{eu_ratio * 100:.1f}%**.",
          "Screening only: confirm on the HS-8 line, check duties/regulation, and talk to buyers before acting.", ""]

    # 1 Big untapped EU gaps
    big = [r for r in rows if r["eu_m"] >= 500e6 and r["in_x"] >= 100e6 and not r["eu_fta_excluded"]]
    big.sort(key=lambda r: r["gap"], reverse=True)
    md += ["## 1. Exports: biggest 'untapped EU' gaps (India proven globally, under-sold to the EU)", "",
           table(["HS4", "Product", "India→World", "EU imports", "EU g", "EU from India", "India share EU",
                  "China share EU", "Gap", "EU barrier flag"],
                 [[r["hs"], r["desc"], fm(r["in_x"]), fm(r["eu_m"]), fp(r["eu_m_g"]), fm(r["eu_in"]),
                   f"{r['in_share_eu'] * 100:.1f}%", f"{r['cn_share_eu'] * 100:.0f}%", fm(r["gap"]), r["flag"]]
                  for r in big[:a.top]]), ""]

    # 2 Niche exports
    niche = [r for r in rows if 100e6 <= r["eu_m"] <= 2e9 and (r["eu_m_g"] or 0) >= 0.10
             and r["in_share_eu"] < 0.05 and r["in_x"] >= 20e6 and (r["in_x_g"] or 0) > 0 and not r["eu_fta_excluded"]]
    niche.sort(key=lambda r: r["gap"], reverse=True)
    md += ["## 2. Exports: niche EU markets (EU $100M–2B, growing ≥10%, India share <5%, India exports growing)", "",
           table(["HS4", "Product", "India→World", "India g", "EU imports", "EU g", "India share EU",
                  "China share EU", "Gap", "EU barrier flag"],
                 [[r["hs"], r["desc"], fm(r["in_x"]), fp(r["in_x_g"]), fm(r["eu_m"]), fp(r["eu_m_g"]),
                   f"{r['in_share_eu'] * 100:.1f}%", f"{r['cn_share_eu'] * 100:.0f}%", fm(r["gap"]), r["flag"]]
                  for r in niche[:a.top]]), ""]

    # 3 Fast-rising India→EU lines (momentum)
    mom = [r for r in rows if r["eu_in"] >= 30e6 and g(eui, r["hs"], B) >= 10e6 and (r["eu_in_g"] or 0) >= 0.5 and not r["eu_fta_excluded"]]
    mom.sort(key=lambda r: r["eu_in_g"], reverse=True)
    md += ["## 3. Exports: momentum — EU imports from India up ≥50% (≥$30M now, ≥$10M base)", "",
           table(["HS4", "Product", "EU from India", "Growth", "India share EU", "EU imports"],
                 [[r["hs"], r["desc"], fm(r["eu_in"]), fp(r["eu_in_g"]), f"{r['in_share_eu'] * 100:.1f}%",
                   fm(r["eu_m"])] for r in mom[:a.top]]), ""]

    # 4 Import niches
    imp = [r for r in rows if 20e6 <= r["in_m"] <= 600e6 and (r["in_m_g"] or 0) >= 0.4]
    imp.sort(key=lambda r: r["in_m_g"], reverse=True)
    md += ["## 4. Imports: fast-growing mid-size Indian import lines ($20–600M, ≥40% growth)", "",
           table(["HS4", "Product", "India imports", "Growth", "China share", "EU share", "India also exports"],
                 [[r["hs"], r["desc"], fm(r["in_m"]), fp(r["in_m_g"]), f"{r['cn_share_in_m'] * 100:.0f}%",
                   f"{r['eu_share_in_m'] * 100:.0f}%", fm(r["in_x"])] for r in imp[:a.top]]), ""]

    # 5 EU-FTA sourcing tilt
    tilt = [r for r in rows if r["in_m"] >= 150e6 and 0.10 <= r["eu_share_in_m"] <= 0.45 and r["cn_share_in_m"] >= 0.25
            and not r["eu_fta_excluded"]]
    tilt.sort(key=lambda r: r["in_m"] * r["cn_share_in_m"], reverse=True)
    md += ["## 5. Imports: EU-FTA sourcing-tilt candidates (EU already 10–45% of India's imports, China ≥25%)", "",
           "When India's FTA cut applies (staged; check the line's category), EU supply gets cheaper vs China.", "",
           table(["HS4", "Product", "India imports", "Growth", "China share", "EU share"],
                 [[r["hs"], r["desc"], fm(r["in_m"]), fp(r["in_m_g"]), f"{r['cn_share_in_m'] * 100:.0f}%",
                   f"{r['eu_share_in_m'] * 100:.0f}%"] for r in tilt[:a.top]]), ""]

    pathlib.Path(a.out).write_text("\n".join(md))
    if a.csv and rows:
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    print(f"wrote {a.out} ({len(rows)} HS-4 lines scored)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
