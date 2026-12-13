# Fact check: working-age-population

Claims to check: README lede, "What stands out", Data counts, the `description`, and the view (title and labels).

Rebuild: `python3 scripts/build.py` (must leave `data/` unchanged). Recompute every number from `data/working-age.csv`, and check a few rows against the archived UN CSV (sum the age groups 15-19 to 60-64; values in thousands) and against the UN's Data Portal or the Demographic Indicators file (total population, e.g. at core/world-population-prospects).

Claims not in the data: UN licence CC BY 3.0 IGO; that revisions are normally biennial (next July 2027) and the Togo correction of 19 January 2026 (UN release note).
