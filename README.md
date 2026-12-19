Where is a ZIP code, and how big is it? This dataset lists all 33,791 ZIP Code Tabulation Areas (ZCTAs), the Census Bureau's map of US ZIP codes, with each one's centre point (latitude and longitude), land and water area, the state and county it mostly lies in, and how many counties and states it crosses.

## What stands out

- **Texas has the most.** It has about 2,000 ZIP code areas, ahead of Pennsylvania, New York and California (about 1,800 each).
- **Sizes vary enormously.** The largest, 99557 in Alaska, covers 13,700 square miles of land, more than the whole of Maryland; the smallest, in Cookeville, Tennessee, and Midtown Manhattan, cover less than a hundredth of a square mile, about a city block. The typical area covers 35 square miles.
- **Not all land has a ZIP code area.** ZCTAs cover about 80% of US land: large stretches of national forest, desert and wilderness with no addresses fall outside them.
- **Many cross boundaries.** About 7,700 areas have at least 5% of their land in a second county, and 90 in a second state. Counting every overlap, however small, about 10,000 touch more than one county and 137 more than one state.

## Data

- `data/zcta.csv`: one row per ZCTA: the five-digit code, state and county (the ones holding most of its land), number of counties and states it overlaps, land and water area in square kilometres and square miles, and the latitude and longitude of its internal point.

Codes are text, to keep leading zeros (00601 is in Puerto Rico). The list covers the 50 states, the District of Columbia, Puerto Rico and the island territories.

## Method and caveats

ZCTAs are not the same as the Postal Service's ZIP codes. The Census Bureau builds them from census blocks, assigning each block to the ZIP code most of its addresses use, so they approximate ZIP code delivery areas; ZIP codes for post office boxes and military mail, and many for single large organisations, have no area and no ZCTA. The set of ZCTAs was drawn for the 2020 census and stays the same until the 2030 census; the Census Bureau republishes them each year in its gazetteer, with small revisions to their measured areas. The internal point lies inside the area, near its centre, so it suits mapping and distance estimates but is not a postal address. State and county come from the Census Bureau's 2020 ZCTA-to-county relationship file: each area takes the county with the largest share of its land, and that county's state, using 2020 county boundaries, so Connecticut appears by its former counties rather than the planning regions used since 2022.

## Source and licence

US Census Bureau, [2026 Gazetteer Files](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html) (ZIP Code Tabulation Areas) and the 2020 ZCTA to County Relationship File, retrieved 19 December 2026 and archived in `archive/`. Census Bureau data are a work of the US federal government, in the public domain in the United States.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) checks on the 2nd of each month for a newer gazetteer (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check. The list of areas changes only after the 2030 census; their measured areas are revised slightly each year.
