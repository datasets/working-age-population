# Provenance

Downloaded 2026-12-13 with `curl` (no key) from `https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_PopulationByAge5GroupSex_Medium.csv.gz` (Last-Modified: Fri, 13 Dec 2024 19:11:50 GMT; 29,948,947 bytes). `sources.json` has the sha256.

The CSV has one row per location, year (1950-2100) and five-year age group (0-4 to 100+), with male, female and total population in thousands on 1 July, medium variant. WPP 2024 gives estimates to 2023 and projections from 2024. This is the original release: the UN's correction for Togo of 19 January 2026 is not included.

## What the build does

`scripts/build.py` keeps the world, SDG regions, geographic regions, subregions, income groups, development groups and countries/areas (dropping the ad hoc and other groupings such as ADB or ECA regions), sums the age groups into under 15, 15-64 and 65+, converts thousands to persons, and computes the working-age share, its one-year change and ten-year average change, and the dependency ratio. Checks: 21 age groups for every location-year; one row per location and year; countries' working-age population adds up to the world total within 0.2% in 1950, 2023 and 2100.

## Licence

United Nations, CC BY 3.0 IGO: "Copyright © 2024 by United Nations, made available under a Creative Commons license CC BY 3.0 IGO". Attribution: United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition.
