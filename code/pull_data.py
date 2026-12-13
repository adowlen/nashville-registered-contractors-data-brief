import requests, json, csv, os, time
BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Registered_Professional_Contractors_view_2/FeatureServer/0"
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
meta = requests.get(BASE, params={"f": "json"}, timeout=60).json()
count = requests.get(BASE + "/query", params={"where": "1=1", "returnCountOnly": "true", "f": "json"}, timeout=60).json()["count"]
rows, offset = [], 0
while True:
    q = requests.get(BASE + "/query", params={"where": "1=1", "outFields": "*", "returnGeometry": "false",
                     "f": "json", "resultOffset": offset, "resultRecordCount": 1000,
                     "orderByFields": "ObjectId"}, timeout=120).json()
    feats = q.get("features", [])
    rows += [f["attributes"] for f in feats]
    if not q.get("exceededTransferLimit") or not feats:
        break
    offset += len(feats)
assert len(rows) == count, (len(rows), count)
with open("data/contractors_raw.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump({"service": BASE, "layer_name": meta.get("name"), "fields": [f["name"] for f in meta.get("fields", [])],
           "editingInfo": meta.get("editingInfo"), "server_count": count, "pulled_rows": len(rows),
           "pulled_at_unix": int(time.time())}, open("data/pull_log.json", "w"), indent=1)
print("pulled", len(rows), "server count", count)
