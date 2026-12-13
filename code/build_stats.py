import pandas as pd, numpy as np, json, os, statistics
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
df = pd.read_csv("data/contractors_raw.csv", dtype=str, keep_default_na=False)
pull = json.load(open("data/pull_log.json"))
N = len(df)
def pct(n, d=N): return round(100*n/d, 2)
city = df.City.str.strip().str.upper(); st = df.ST.str.strip().str.upper()
company = df.Company_Name.str.strip().str.upper()
prof = df.Prof__Type.value_counts()
comp_rows = company.value_counts()
comp_prof = df.groupby(company).Prof__Type.nunique()
city_counts = city.value_counts()
stats = {
 "dataset": "Registered Professional Contractors (Registered_Professional_Contractors_view_2, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County (NashvilleOpenData org services2.arcgis.com/HdTo6HJqh92wn4D8)",
 "snapshot_date": "2026-12-13", "rows": N, "server_count": pull["server_count"],
 "unit": "one row = one company-by-profession-type registration record as published; a company registered under several profession types appears once per type. Row counts are registration counts, not company counts.",
 "basis": "Company identity is the Company_Name string trimmed and uppercased, exactly as recorded with no merging of name variants. City and state are the recorded City/ST strings trimmed and uppercased, unmerged (misspellings and variants stay separate and are reported).",
 "companies": int(company.nunique()),
 "rows_per_company_mean_derived": round(N/company.nunique(), 2),
 "rows_per_company_median": float(comp_rows.median()),
 "profession_types": int(df.Prof__Type.nunique()),
 "top_professions": [{"type": k, "rows": int(v), "share_pct": pct(v)} for k, v in prof.head(12).items()],
 "top2_professions_rows": int(prof.head(2).sum()), "top2_professions_share_pct": pct(prof.head(2).sum()),
 "top10_professions_share_pct": pct(prof.head(10).sum()),
 "profession_types_under_10_rows": int((prof < 10).sum()),
 "profession_types_under_10_rows_total_rows": int(prof[prof < 10].sum()),
 "single_profession_companies": int((comp_prof == 1).sum()),
 "single_profession_companies_share_pct": pct(int((comp_prof == 1).sum()), int(company.nunique())),
 "companies_5plus_professions": int((comp_prof >= 5).sum()),
 "companies_10plus_professions": int((comp_prof >= 10).sum()),
 "max_professions_one_company": int(comp_prof.max()),
 "max_rows_one_company": int(comp_rows.max()),
 "top_companies_by_rows": [{"company": k, "rows": int(v)} for k, v in comp_rows.head(10).items()],
 "top10_companies_rows": int(comp_rows.head(10).sum()),
 "top10_companies_share_pct": pct(comp_rows.head(10).sum()),
 "geography": {
   "nashville_city_rows": int((city == "NASHVILLE").sum()),
   "nashville_city_share_pct": pct(int((city == "NASHVILLE").sum())),
   "other_city_rows": int((city != "NASHVILLE").sum()),
   "tn_rows": int((st == "TN").sum()), "non_tn_rows": int((st != "TN").sum()),
   "non_tn_st_values": dict(Counter(st[st != "TN"])),
   "distinct_city_strings": int(city.nunique()),
   "top_cities": [{"city": k, "rows": int(v), "share_pct": pct(v)} for k, v in city_counts.head(12).items()],
   "city_string_variants": {k: int(city_counts.get(k, 0)) for k in
     ["NASHVILE", "WHTIES CREEK", "WHITES CREEK", "GOODLETTESVILLE", "GOODLETTSVILLE",
      "MT JULIET", "MT. JULIET", "MOUNT JULIET", "LAVERGNE", "LA VERGNE"]},
 },
 "zip_blank_rows": int((df.ZIP.str.strip() == "").sum()),
 "duplicate_rows_excluding_objectid": int(df.duplicated(subset=[c for c in df.columns if c != "ObjectId"]).sum()),
 "human_scale_derived": {
   "registrations_per_company": round(N/company.nunique(), 2),
   "nashville_address_one_in": round(N/int((city == "NASHVILLE").sum()), 2),
   "general_contractor_one_in": round(N/int(prof.iloc[0]), 2)},
}
# internal control: profession counts and city counts each reproduce N; company rows sum to N
assert int(prof.sum()) == N and int(city_counts.sum()) == N and int(comp_rows.sum()) == N
stats["internal_control"] = "profession-type counts, city-string counts, and per-company row counts each sum to the full row count exactly"
json.dump(stats, open("stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1)[:3000])
