Three quarters of the net growth in the world's working-age population between 2023 and 2050 will be in Sub-Saharan Africa, on UN projections: 640 million of the 860 million extra people aged 15 to 64. This dataset gives the population aged under 15, 15 to 64, and 65 and over, with working-age growth rates and the dependency ratio, for 237 countries and areas and for world, regional and income-group totals, every year from 1950 to 2100. Figures to 2023 are UN estimates; later years are the UN's medium-variant projections, from World Population Prospects 2024.

## What stands out

- **Sub-Saharan Africa accounts for most of the projected growth.** Its population aged 15 to 64 was 677 million in 2023, 13% of the world's; the UN projects 1.3 billion by 2050, 22%. Over the same years the world's grows from 5.3 billion to 6.1 billion.
- **Mexico's boom is over.** Its working-age population grew about 3% a year through the 1970s and 1980s. Growth slowed to about 1.3% a year in the decade to 2023 and is projected to stop around 2050, at 98 million. Sub-Saharan Africa's grew about 3% a year in the decade to 2023.
- **China's has already peaked.** China had 1 billion people aged 15 to 64 in 2015; the UN projects 745 million by 2050 and 290 million by 2100. India's grows until about 2050.
- **The world's working-age population peaks around 2070**, at about 6.3 billion.

## Data

- `data/working-age.csv`: one row per location and year, 1950 to 2100 (43,941 rows): total population; population under 15, 15 to 64, and 65 and over; the working-age share; working-age growth over one year and as a ten-year average; and the dependency ratio. Locations are 237 countries and areas plus the world, the UN's SDG regions (such as Sub-Saharan Africa), continents, subregions, income groups and development groups: filter on `location_type`. Aggregates overlap, even within a type (the Americas contains Northern America and Latin America), so never add aggregate rows; use `location_type` = `country` for country totals.
- `data/working-age-growth-selected.csv`: ten-year average working-age growth for Mexico, Sub-Saharan Africa, China and the world, 1960 to 2100, as in the chart (141 rows).

## Caveats

- **Projections are not forecasts of migration pressure.** A growing working-age population is one push factor among many; whether people move depends on jobs, wages, policy and networks. Projections after 2023 assume the UN's medium path for fertility, mortality and migration and will be revised.
- **These are the original WPP 2024 tables.** They do not include the UN's correction for Togo of 19 January 2026 (Togo's 2023 population: 9.3 million here, 8.2 million corrected; see the [release note](https://population.un.org/wpp/assets/Files/WPP2024_Release-Note-rev1.pdf)).
- **15 to 64 is a convention.** It does not measure who works: many people aged 15 to 24 study, and many people over 64 work.

## Source and licence

United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition: [population by five-year age group, both sexes, medium variant](https://population.un.org/wpp/downloads) (CSV), downloaded on 13 December 2026 and archived in `archive/`.

Licence: [CC BY 3.0 IGO](http://creativecommons.org/licenses/by/3.0/igo/); credit the UN Population Division, World Population Prospects 2024. Summary indicators (births, deaths, fertility, life expectancy) from the same release are at [core/world-population-prospects](https://datahub.io/core/world-population-prospects).

## Upkeep

Frozen snapshot of WPP 2024. Revisions are normally every two years, and the next is scheduled for July 2027; `scripts/build.py` rebuilds the tables from the archived CSV, with checks.
