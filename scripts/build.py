"""Build data/zcta.csv from the Census Gazetteer ZCTA file in archive/."""
import csv, glob, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
path = sorted(glob.glob(os.path.join(ROOT, "archive", "*_Gaz_zcta_national.txt")))[-1]
vintage = os.path.basename(path)[:4]
with open(path, newline="", encoding="utf-8") as f:
    r = csv.DictReader(f, delimiter="|")
    r.fieldnames = [h.strip() for h in r.fieldnames]
    assert r.fieldnames == ["GEOID", "GEOIDFQ", "ALAND", "AWATER", "ALAND_SQMI", "AWATER_SQMI", "INTPTLAT", "INTPTLONG"], r.fieldnames
    rows = [{k: v.strip() for k, v in row.items()} for row in r]
STATES = {"01": "AL", "02": "AK", "04": "AZ", "05": "AR", "06": "CA", "08": "CO", "09": "CT", "10": "DE", "11": "DC", "12": "FL", "13": "GA", "15": "HI",
          "16": "ID", "17": "IL", "18": "IN", "19": "IA", "20": "KS", "21": "KY", "22": "LA", "23": "ME", "24": "MD", "25": "MA", "26": "MI", "27": "MN",
          "28": "MS", "29": "MO", "30": "MT", "31": "NE", "32": "NV", "33": "NH", "34": "NJ", "35": "NM", "36": "NY", "37": "NC", "38": "ND", "39": "OH",
          "40": "OK", "41": "OR", "42": "PA", "44": "RI", "45": "SC", "46": "SD", "47": "TN", "48": "TX", "49": "UT", "50": "VT", "51": "VA", "53": "WA",
          "54": "WV", "55": "WI", "56": "WY", "60": "AS", "66": "GU", "69": "MP", "72": "PR", "78": "VI"}
# Counties overlapping each ZCTA, with the land (or, failing that, water) area they share
parts = {}
with open(os.path.join(ROOT, "archive", "tab20_zcta520_county20_natl.txt"), newline="", encoding="utf-8-sig") as f:
    for p in csv.DictReader(f, delimiter="|"):
        z = p["GEOID_ZCTA5_20"].strip()
        if z:
            parts.setdefault(z, []).append((int(p["AREALAND_PART"] or 0), int(p["AREAWATER_PART"] or 0), p["GEOID_COUNTY_20"], p["NAMELSAD_COUNTY_20"]))
for row in rows:
    assert len(row["GEOID"]) == 5 and row["GEOID"].isdigit(), row
with open(os.path.join(ROOT, "data", "zcta.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["zcta", "state", "county_fips", "county", "counties", "states", "land_area_sq_km", "water_area_sq_km", "land_area_sq_mi", "water_area_sq_mi", "latitude", "longitude"])
    for row in sorted(rows, key=lambda x: x["GEOID"]):
        ps = parts[row["GEOID"]]
        main = max(ps)  # the county holding most of the ZCTA's land
        states = {c[:2] for _, _, c, _ in ps}
        w.writerow([row["GEOID"], STATES[main[2][:2]], main[2], main[3], len(ps), len(states), f"{int(row['ALAND']) / 1e6:.3f}", f"{int(row['AWATER']) / 1e6:.3f}", row["ALAND_SQMI"], row["AWATER_SQMI"],
                    f"{float(row['INTPTLAT']):.6f}", f"{float(row['INTPTLONG']):.6f}"])
print(len(rows), "ZCTAs from the", vintage, "gazetteer")
