"""Build the share of employed people aged 15 to 64 who work from home usually, sometimes or never, in European
countries, from Eurostat dataset lfsa_ehomp (EU Labour Force Survey), via the dissemination API:
https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/lfsa_ehomp/A.PC...Y15-64.EMP.?format=SDMX-CSV
Writes data/work-from-home.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/lfsa_ehomp/A.PC...Y15-64.EMP.?format=SDMX-CSV"
GEO = {
    "EU27_2020": "European Union (27)", "EA21": "Euro area (21)", "AT": "Austria", "BA": "Bosnia and Herzegovina",
    "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia",
    "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia",
    "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom",
}
FLAGS = {"b": "break in series", "d": "definition differs", "u": "low reliability"}  # Eurostat flag letters
# (frequency, sex) -> output column
COLS = {("USU", "T"): "usually_pct", ("SMT", "T"): "sometimes_pct", ("NVR", "T"): "never_pct",
        ("USU", "F"): "usually_women_pct", ("USU", "M"): "usually_men_pct"}


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    vals = {}
    for r in csv.DictReader(io.StringIO(text)):
        assert r["unit"] == "PC" and r["age"] == "Y15-64" and r["wstatus"] == "EMP", r
        col = COLS.get((r["frequenc"], r["sex"]))
        if col is None or r["OBS_VALUE"] == "":
            continue
        assert r["geo"] in GEO, f"new geography {r['geo']}: add it to GEO"
        assert set(r["OBS_FLAG"]) <= set(FLAGS), f"new flag {r['OBS_FLAG']}: add it to FLAGS"
        v = vals.setdefault((r["geo"], int(r["TIME_PERIOD"])), {"flags": set()})
        v[col] = f"{float(r['OBS_VALUE']):g}"
        if r["sex"] == "T":
            v["flags"] |= set(r["OBS_FLAG"])
    order = list(GEO)
    cols = list(COLS.values())
    rows = [[geo, GEO[geo], year] + [v.get(c, "") for c in cols] + ["; ".join(FLAGS[c] for c in "bdu" if c in v["flags"])]
            for (geo, year), v in sorted(vals.items(), key=lambda kv: (order.index(kv[0][0]), kv[0][1]))]
    assert len(rows) > 900 and any(r[0] == "EU27_2020" and r[2] >= 2024 for r in rows), len(rows)
    with open(ROOT / "data" / "work-from-home.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo_code", "country", "year"] + cols + ["notes"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {min(r[2] for r in rows)}-{max(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
