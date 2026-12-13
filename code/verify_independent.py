import csv, json, os
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
rows = list(csv.DictReader(open("data/contractors_raw.csv")))
stats = json.load(open("stats.json"))
checks = {}
checks["rows"] = len(rows) == stats["rows"]
companies = Counter(r["Company_Name"].strip().upper() for r in rows)
checks["companies"] = len(companies) == stats["companies"]
prof = Counter(r["Prof__Type"] for r in rows)
checks["profession_types"] = len(prof) == stats["profession_types"]
checks["top_profession"] = prof.most_common(1)[0] == (stats["top_professions"][0]["type"], stats["top_professions"][0]["rows"])
city = Counter(r["City"].strip().upper() for r in rows)
checks["nashville_rows"] = city["NASHVILLE"] == stats["geography"]["nashville_city_rows"]
checks["tn_rows"] = sum(1 for r in rows if r["ST"].strip().upper() == "TN") == stats["geography"]["tn_rows"]
comp_prof = {}
for r in rows:
    comp_prof.setdefault(r["Company_Name"].strip().upper(), set()).add(r["Prof__Type"])
checks["single_profession_companies"] = sum(1 for v in comp_prof.values() if len(v) == 1) == stats["single_profession_companies"]
checks["max_rows_one_company"] = max(companies.values()) == stats["max_rows_one_company"]
out = {"checks": checks, "pass": all(checks.values()),
       "recomputed": {"rows": len(rows), "companies": len(companies), "top_profession": prof.most_common(1)[0],
                      "nashville_rows": city["NASHVILLE"]}}
json.dump(out, open("data/verify_independent_output.json", "w"), indent=1)
print(out)
assert out["pass"]
