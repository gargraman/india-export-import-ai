#!/usr/bin/env python3
"""
comtrade_pull.py — pull UN Comtrade annual goods trade (HS) via the keyless public *preview* API,
batched so every HS-4 (or HS-2/HS-6) code is covered despite the 500-record preview cap. Stdlib only.

USAGE
    python3 scripts/comtrade_pull.py --reporter 699 --partner 0   --flow X --periods 2022,2025 --level 4 --out in_x_world.csv
    python3 scripts/comtrade_pull.py --reporter 97  --partner 699 --flow M --periods 2022,2025 --level 4 --out eu_m_india.csv
    python3 scripts/comtrade_pull.py --reporter 699 --partner 156 --flow M --periods 2025 --level 2 --out in_m_china_hs2.csv
    python3 scripts/comtrade_pull.py ... --codes 6109,6203,6403          # explicit codes instead of a whole level

ARGS
    --reporter   M49 code of the reporting economy (699 = India, 97 = EU-27, 842 = USA, 156 = China, 784 = UAE)
    --partner    partner code (0 = World)
    --flow       X (exports) or M (imports)
    --periods    comma list of years
    --level      2 | 4 | 6 (HS digits) — codes taken from the Comtrade HS reference file (cached in --cache)
    --batch      codes per call (default 200; the preview API allows ONE period per call)
    --sleep      seconds between calls (default 1.2; the preview API is rate limited)
    --cache      dir for the HS reference JSON (default ~/.cache/comtrade)

OUTPUT CSV columns: reporter,partner,flow,period,hs,value_usd,net_kg
NOTES
    * Preview data = Comtrade's published values (India's figures come from DGCI&S). Values in USD, FOB for X, CIF for M.
    * No API key needed. For larger pulls get a free key and use the /data/v1/get endpoint instead.
    * Never hardcode secrets here; this script uses none.
"""
from __future__ import annotations

import argparse
import csv
import http.client
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

BASE = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
REF = "https://comtradeapi.un.org/files/v1/app/reference/HS.json"
UA = {"User-Agent": "comtrade-pull/1.0 (research script)"}


def get_json(url: str, tries: int = 4) -> dict:
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            if e.code == 400:
                raise SystemExit(f"HTTP 400: {body}")
            wait = 5 * (i + 1)
            print(f"  retry {i + 1} after {e} {body} (sleep {wait}s)", file=sys.stderr)
            time.sleep(wait)
        except (urllib.error.URLError, TimeoutError, ValueError, OSError, http.client.HTTPException) as e:
            wait = 5 * (i + 1)
            print(f"  retry {i + 1} after {e} (sleep {wait}s)", file=sys.stderr)
            time.sleep(wait)
    raise SystemExit(f"failed: {url}")


def hs_codes(level: int, cache: pathlib.Path) -> list[str]:
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / "HS.json"
    if not f.exists():
        f.write_text(json.dumps(get_json(REF)))
    res = json.loads(f.read_text())["results"]
    return sorted(x["id"] for x in res if x["id"].isdigit() and len(x["id"]) == level)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reporter", required=True)
    ap.add_argument("--partner", default="0")
    ap.add_argument("--flow", required=True, choices=["X", "M"])
    ap.add_argument("--periods", required=True)
    ap.add_argument("--level", type=int, choices=[2, 4, 6], default=4)
    ap.add_argument("--codes")
    ap.add_argument("--batch", type=int)
    ap.add_argument("--sleep", type=float, default=1.2)
    ap.add_argument("--cache", default=str(pathlib.Path.home() / ".cache" / "comtrade"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)

    periods = a.periods.split(",")
    codes = a.codes.split(",") if a.codes else hs_codes(a.level, pathlib.Path(a.cache))
    batch = a.batch or 200          # preview: ONE period per call, <=500 records
    rows = []
    jobs = [(p, i) for p in periods for i in range(0, len(codes), batch)]
    for n, (period, i) in enumerate(jobs, 1):
        chunk = codes[i:i + batch]
        url = (f"{BASE}?reporterCode={a.reporter}&partnerCode={a.partner}&flowCode={a.flow}"
               f"&period={period}&cmdCode={','.join(chunk)}&maxRecords=500")
        d = get_json(url)
        if d.get("error"):
            print(f"  API error: {d['error']}", file=sys.stderr)
        data = d.get("data") or []
        if len(data) >= 500:
            print(f"  WARNING batch {i // batch} hit the 500 cap; lower --batch", file=sys.stderr)
        for r in data:
            if r.get("partner2Code", 0) != 0 or str(r.get("customsCode")) != "C00" or str(r.get("motCode")) != "0":
                continue
            rows.append([a.reporter, a.partner, a.flow, r["period"], r["cmdCode"],
                         round(r.get("primaryValue") or 0, 2), round(r.get("netWgt") or 0, 2)])
        print(f"call {n}/{len(jobs)} ({period}): {len(data)} rows", file=sys.stderr)
        time.sleep(a.sleep)
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["reporter", "partner", "flow", "period", "hs", "value_usd", "net_kg"])
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {a.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
