# Sources - Nashville Registered Professional Contractors, 2026-12-13

Per-figure source audit. Every figure in brief-draft.md traces to stats.json, which reproduces from data/contractors_raw.csv via code/build_stats.py; code/verify_independent.py recomputes the decisive figures from the CSV with a separate standard-library implementation.

## Primary dataset
- Registered Professional Contractors, Registered_Professional_Contractors_view_2, ArcGIS FeatureServer layer 0, Metropolitan Government of Nashville and Davidson County (NashvilleOpenData org, services2.arcgis.com/HdTo6HJqh92wn4D8). Pulled 2026-12-13 with code/pull_data.py; server count 8,181, pulled rows 8,181 (data/pull_log.json). Fields: Company_Name, Prof__Type, Address, City, ST, ZIP, Lon, Lat, ObjectId. No status, issue-date, or expiry field is published in the service.
- The 8,167 count for December 11, 2026 is the verified-live count recorded in hidden_files/leads_log.md when the lead was banked and chosen; the 14-row growth is derived from the two counts.

## Context sources (not figure sources)
- Metro Nashville Department of Codes and Building Safety, nashville.gov/departments/codes: Metro Codes is responsible for licensing building and trade contractors; contractor registration is a Permitting Division function. Read 2026-12-13.
- Metro Nashville Codes e-Permits page, nashville.gov/departments/codes/construction-and-permits/e-permits-system: registered contractors may apply for trade and some building permits, schedule inspections, and renew licenses and registrations through ePermits; only registered licensed contractors can establish an online account. Read 2026-12-13.
- Prior series briefs named for context (building permits issued 2026-11-03, building permit applications 2026-11-04, trade permits 2026-11-07): published Machine Readable packages; no figure from them is used in this brief.

## Derived figures
Labeled derived in the brief and computed in stats.json: mean registrations per company (8,181 / 2,357 = 3.47), single-profession company share (141 / 2,357 = 5.98 percent) and its complement (94.02 percent), top-10 company share (172 / 8,181 = 2.10 percent), profession-type shares (rows / 8,181), top-2 and top-10 profession shares (39.19 and 68.48 percent), city-string shares (rows / 8,181), other-city share (2,833 / 8,181 = 34.63 percent), human-scale conversions (3.47 registrations per company; 1 in 1.53 registrations carries a Nashville address), and register growth since December 11 (8,181 - 8,167 = 14 rows).
