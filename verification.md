# Verification - Nashville Registered Professional Contractors brief, 2026-12-13

Python environment: system python3 (pandas, numpy, requests, matplotlib, Pillow verified importing together).

## Thesis (story gate 13.1, recorded before the full analysis, in reviewer-notes.md)
Nashville's registered-contractor register counts registrations, not contractors: its rows collapse to far fewer companies because a typical company is registered under several profession types at once, and the register's addresses sit mostly in Nashville with the rest in nearby Tennessee communities.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: no numeric field enters any rate. ZIP is blank on 111 rows and is excluded from every denominator (no ZIP rate is computed). Lat/Lon record no zero and no null values (Lat range 35.94120278 to 36.42310172, Lon -87.0822339 to -86.49688629), asserted in the audit. "Unknown" therefore enters no rate denominator.
- Matched-vs-excluded sample (polarity check): the only exclusion-style filter is ST == TN; the audit prints a 3-row matched sample and both excluded rows (ST recorded as TM, Nashville city string), confirming the inequality direction. 8,179 rows record TN, 2 record TM.
- Numerator/denominator unit agreement: every share is registration rows over registration rows for the stated population, except company shares, which are companies over the 2,357 company strings; each is labeled. Asserted in the audit: Nashville-city rows 5,348 + other-city rows 2,833 = 8,181; profession counts sum to 8,181; per-company row counts sum to 8,181.
- Categorical exhaustiveness: the audit records the full Counter of Prof__Type (111 values), City (39 values), and ST (2 values) in data/audit_output.txt. No hardcoded categorical filter is used; rankings are the top recorded strings by rows, and every printed group carries its row count (smallest printed groups: single-row profession types, flagged as 1 row).
- Duplicate check: 1 duplicate row excluding ObjectId; retained as recorded (it is 1 of 8,181 rows and moves no printed share at two decimals).

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the single service. No spatial or relational join, so street-snapping and match-rate items are not applicable. In particular, no county boundary join was performed, and the brief makes no Davidson County share claim.
- Physical scale: 8,181 registration rows, 2,357 company strings, 111 profession types, 39 city strings, printed alongside the shares in the brief.
- Built-in internal control group: profession-type counts, city-string counts, and per-company row counts each reproduce the full 8,181 row count exactly (audit control lines). The independent verifier's csv-only recomputation also reproduces stats.json (data/verify_independent_output.json).

## Methods checklist (Section 3)
- Base rates and exposure: shares are over the full recorded population of each stated group (all rows, or all company strings), not samples. The service records registrations only: no permit-volume, firm-size, or population exposure denominator exists in it, and the brief implies no per-firm activity pattern.
- Direction of causality: no causal claim is made; the "What this might mean" section carries the strongest alternatives (registration optionality/bundling; unmerged name and city strings) alongside the reading.
- Category and definition changes over the window: the service is a snapshot with no date or status field, so no time-window comparison is made. Recording patterns are findings: 111 profession strings including recorded misspellings, city-string variants (NASHVILE 8 rows, WHTIES CREEK 5, GOODLETTESVILLE 4, Mt. Juliet under three strings), ST recorded as TM on 2 rows, ZIP blank on 111 rows.
- Exact date range: snapshot pulled 2026-12-13, stated in the brief, stats.json, and Methods. The December 11 count (8,167) is the leads-log verified count; growth of 14 rows is labeled derived.
- Joins: none. Match-rate item not applicable; the internal controls above are recorded instead.
- Small counts: every ranked group is printed with its row count; 58 profession types under 10 rows are reported as a group (235 rows combined) and single-row types are flagged where named. Percentages are never printed on a group without its count.
- Official definitions: field labels (Company_Name, Prof__Type, City, ST) are the service's own; Metro Codes' licensing/registration role is cited from nashville.gov in sources.md.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library). Output: data/verify_independent_output.json. PASS: all 8 checks pass - rows 8,181; companies 2,357; profession types 111; top profession General Contractor License 2,175; Nashville-city rows 5,348; TN rows 8,179; single-profession companies 141; max rows one company 22.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests for pull; pandas/numpy for audit and build; matplotlib for charts; standard library only for the verifier; Pillow for the hero composite).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (8,181 / 2,357 = 3.47; 141 / 2,357 = 5.98 percent, complement 94.02 percent; 172 / 8,181 = 2.10 percent; 3,206 / 8,181 = 39.19 percent; 5,348 / 8,181 = 65.37 percent; 2,833 / 8,181 = 34.63 percent; 1 in 1.53 Nashville-address conversion; 8,181 - 8,167 = 14 rows).

## Story gate (Section 13)
- Thesis: above, recorded before the full analysis.
- Cold reader: COMPLETED 2026-12-13 (fresh reader, finished brief only, no stats or notes). Return: (1) Point: "Nashville's contractor register looks like 8,181 contractors but is really 2,357 company name strings holding an average of 3.47 profession registrations each, almost all with Tennessee addresses concentrated in Nashville, and with no status field to tell current registrations from lapsed ones." (2) Most memorable number: "141 companies (5.98 percent) registered under a single profession type - because it flips the intuitive picture of a register full of single-trade shops; nearly every company on paper is multi-credentialed." (3) Bored/lost: the profession-types ranking and geography city list (long percentage runs), and repeated unmerged-string caveats making the headline company count feel soft. Story gate PASS: the returned point matches the recorded thesis in substance (registrations not contractors, multi-type companies, Nashville-concentrated Tennessee addresses); the memorable number is the headline finding inverted (single-profession rarity is the multi-credential finding); the boredom note targets evidence lists that carry the audit burden, so no structure change was made and no figure was changed by the story pass.
- Human-scale conversion: headline section carries derived conversions - about three and a half registrations per company, and roughly 1 registration in 1.53 carrying a Nashville address (stats.json human_scale_derived).

## Hero check
PASS (2026-12-13): hero art generated (hero_source/ webp - one hard-hatted contractor fanning a stack of glowing trade credential cards that trail into a ribbon across a Nashville skyline construction site, dark charcoal / amber / teal, narrative scene carrying the one-company-many-registrations argument), headline composited with code/hero_composite.py over a dark scrim, hero.png viewed: headline and source line fully legible on a clean field.

## Chart check
All three charts viewed after rendering (rows vs companies, top 10 profession types, top 10 city strings): no clipping, values labeled, each chart prints its basis on the axis (registration rows, recorded strings unmerged, snapshot date). No figures from different scopes are juxtaposed without labels; the rows-vs-companies chart labels both units.

## Privacy check
The brief names no individual: figures are aggregates by profession type, city string, and company-string counts. The largest company string is reported as a row count (22) without naming the company in the brief; company names appear only in stats.json top-10 as published register strings.
