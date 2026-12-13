#!/usr/bin/env python3
"""Build data/ from UN World Population Prospects 2024, population by five-year age group (medium variant),
archived in archive/. Working age is 15-64."""
import csv, gzip
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "archive" / "WPP2024_PopulationByAge5GroupSex_Medium.csv.gz"
OUT = ROOT / "data"
LAST_ESTIMATE = 2023  # WPP 2024: estimates to 2023, projections (medium variant) from 2024
TYPES = {"World": "world", "SDG region": "sdg_region", "Geographic region": "region", "Subregion": "subregion",
         "Income group": "income_group", "Development group": "development_group", "Country/Area": "country"}
WORKING = {f"{a}-{a + 4}" for a in range(15, 65, 5)}
YOUNG = {"0-4", "5-9", "10-14"}
CHART = [("MEX", "mexico"), ("1834", "sub_saharan_africa"), ("CHN", "china"), ("900", "world")]  # ISO3 or UN LocID

pop = defaultdict(lambda: [0.0, 0.0, 0.0])  # (locid, year) -> [under 15, 15-64, 65+], thousands
meta, n_groups = {}, defaultdict(int)
with gzip.open(SRC, "rt", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        t = TYPES.get(r["LocTypeName"])
        if not t:
            continue  # ad hoc and other groupings
        assert r["Variant"] == "Medium"
        key = (r["LocID"], int(r["Time"]))
        i = 0 if r["AgeGrp"] in YOUNG else 1 if r["AgeGrp"] in WORKING else 2
        pop[key][i] += float(r["PopTotal"])
        n_groups[key] += 1
        meta[r["LocID"]] = (r["Location"], r["ISO3_code"], t, int(r["SortOrder"] or 0))

assert all(v == 21 for v in n_groups.values()), "expected 21 age groups per location-year"
order = sorted(meta, key=lambda k: (list(TYPES.values()).index(meta[k][2]), meta[k][0]))
rows, rows_by_loc = [], defaultdict(list)
for loc in order:
    name, iso3, t, _ = meta[loc]
    for y in range(1950, 2101):
        young, work, old = pop[(loc, y)]
        total = young + work + old
        prev, prev10 = pop.get((loc, y - 1)), pop.get((loc, y - 10))
        rows.append(dict(
            location=name, iso3=iso3, location_type=t, year=y,
            period="estimate" if y <= LAST_ESTIMATE else "projection",
            population=round(total * 1000), working_age=round(work * 1000), under_15=round(young * 1000), aged_65_plus=round(old * 1000),
            working_age_share_pct=round(100 * work / total, 2),
            working_age_change_pct=round(100 * (work / prev[1] - 1), 2) if prev and prev[1] else "",
            working_age_change_10y_pct=round(100 * ((work / prev10[1]) ** 0.1 - 1), 2) if prev10 and prev10[1] else "",
            dependency_ratio=round(100 * (young + old) / work, 1),
        ))
        rows_by_loc[loc].append(rows[-1])
fields = list(rows[0])
with open(OUT / "working-age.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

# Chart lookup: countries by ISO3 code, aggregates by UN location id.
by = {}
for loc in order:
    name, iso3, t, _ = meta[loc]
    for r in rows_by_loc[loc]:
        by[(iso3 if t == "country" else loc, r["year"])] = r
chart = []
for y in range(1960, 2101):
    chart.append(dict(year=y, **{short: by[(code, y)]["working_age_change_10y_pct"] for code, short in CHART}))
with open(OUT / "working-age-growth-selected.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year"] + [s for _, s in CHART], lineterminator="\n")
    w.writeheader()
    w.writerows(chart)

# Checks
assert len({(r["location"], r["location_type"], r["year"]) for r in rows}) == len(rows)
world = {r["year"]: r for r in rows if r["location_type"] == "world"}
countries = defaultdict(int)
for r in rows:
    if r["location_type"] == "country":
        countries[r["year"]] += r["working_age"]
for y in (1950, 2023, 2100):
    assert abs(countries[y] / world[y]["working_age"] - 1) < 0.002, (y, countries[y], world[y]["working_age"])
print(f"ok: {len(rows)} rows, {len(order)} locations ({sum(1 for k in order if meta[k][2] == 'country')} countries)")
