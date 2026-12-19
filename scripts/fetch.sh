#!/bin/sh
# Download the newest Census Gazetteer file for ZIP Code Tabulation Areas into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
base=https://www2.census.gov/geo/docs/maps-data/data/gazetteer
year=$(date -u +%Y)
for y in $year $((year - 1)); do
  if curl -fsSL -A "$ua" "$base/${y}_Gazetteer/${y}_Gaz_zcta_national.zip" -o archive/zcta.zip; then
    rm -f archive/*_Gaz_zcta_national.txt
    unzip -o -q archive/zcta.zip -d archive && rm archive/zcta.zip
    # ZCTA-to-county relationship (2020 ZCTAs, used until the 2030 census redraws them)
    curl -fsSL -A "$ua" https://www2.census.gov/geo/docs/maps-data/data/rel2020/zcta520/tab20_zcta520_county20_natl.txt -o archive/tab20_zcta520_county20_natl.txt
    exit 0
  fi
done
echo "no gazetteer file found" >&2; exit 1
