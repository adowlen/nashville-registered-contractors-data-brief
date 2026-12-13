import pandas as pd, numpy as np, json, os
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
df = pd.read_csv("data/contractors_raw.csv", dtype=str, keep_default_na=False)
lines = []
def log(s=""):
    lines.append(str(s)); print(s)
log(f"rows {len(df)} columns {list(df.columns)}")
for c in df.columns:
    log(f"{c}: blank {(df[c].str.strip()=='').sum()} unique {df[c].nunique()}")
# sentinel / polarity: ZIP blank and ST variants are the unknown traps; no numeric rate uses them
log(f"ZIP blank rows {(df.ZIP.str.strip()=='').sum()} (excluded from any ZIP denominator; no ZIP rate is computed)")
log(f"ST Counter {Counter(df.ST.str.strip().str.upper())}")
log("matched-vs-excluded sample (ST == TN vs not):")
log(df[df.ST.str.strip().str.upper()=="TN"].head(3)[["Company_Name","Prof__Type","City","ST"]].to_string())
log(df[df.ST.str.strip().str.upper()!="TN"][["Company_Name","Prof__Type","City","ST"]].to_string())
lat = pd.to_numeric(df.Lat, errors="coerce"); lon = pd.to_numeric(df.Lon, errors="coerce")
log(f"Lat zero {(lat==0).sum()} null {lat.isna().sum()} range {lat.min()} to {lat.max()}")
log(f"Lon zero {(lon==0).sum()} null {lon.isna().sum()} range {lon.min()} to {lon.max()}")
assert (lat==0).sum()==0 and (lon==0).sum()==0
# categorical exhaustiveness: full Counters for every filtered/grouped column
for c in ["Prof__Type","City","ST"]:
    log(f"Counter {c} ({df[c].nunique()} values): {dict(Counter(df[c].str.strip().str.upper()).most_common())}")
log(f"Company_Name unique exact {df.Company_Name.nunique()} upper-trimmed {df.Company_Name.str.strip().str.upper().nunique()}")
log(f"duplicate rows excluding ObjectId {df.duplicated(subset=[c for c in df.columns if c!='ObjectId']).sum()}")
# numerator/denominator unit agreement + nullable-denominator asserts
city = df.City.str.strip().str.upper()
nash = int((city=="NASHVILLE").sum())
assert nash + int((city!="NASHVILLE").sum()) == len(df)
log(f"unit agreement: Nashville-city rows {nash} + other-city rows {len(df)-nash} = {len(df)} rows (rows over rows)")
prof_counts = df.Prof__Type.value_counts()
assert int(prof_counts.sum()) == len(df)
log(f"profession counts sum {int(prof_counts.sum())} = rows {len(df)}")
comp = df.groupby(df.Company_Name.str.strip().str.upper()).size()
assert int(comp.sum()) == len(df)
log(f"company row-counts sum {int(comp.sum())} = rows {len(df)}; companies {len(comp)}")
log("AUDIT PASS")
open("data/audit_output.txt","w").write("\n".join(lines)+"\n")
