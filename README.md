# Nashville Registered Contractors - 8,181 Registrations, 2,357 Companies (Machine Readable brief, 2026-12-13)

Analysis of Metro Nashville's Registered Professional Contractors register (8,181 company-by-profession-type rows, 111 profession types, pulled 2026-12-13): how registrations collapse to 2,357 distinct company name strings (mean 3.47 registrations per company, derived; only 141 companies registered under a single profession type), how the register splits by profession type, and where its addresses sit by recorded city and state strings. Company identity is the Company_Name string trimmed and uppercased, unmerged; city and state are recorded strings, unmerged. The published service carries no status, issue-date, or expiry field, so no figure distinguishes current from lapsed registrations.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before the full analysis) and challenge list
- charts/ - three data charts (matplotlib)
- hero.png - generated illustration with composited headline (hero-headline.txt, code/hero_composite.py)
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - contractors_raw.csv and contractors_raw.csv.gz (8,181 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests (plus standard library json, csv, os, time)
- audit.py: pandas, numpy (plus standard library json, os, collections)
- build_stats.py: pandas, numpy (plus standard library json, os, statistics, collections)
- charts.py: matplotlib (plus standard library json, os, textwrap)
- verify_independent.py: standard library only (csv, json, os, collections)
- hero_composite.py: Pillow (plus standard library glob, os)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville registered contractors: 8,181 registrations, 2,357 companies" (2026-12-13)

Part of Machine Readable: https://adowlen.github.io/machine-readable/
