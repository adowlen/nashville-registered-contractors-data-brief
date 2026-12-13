# Nashville registered contractors: 8,181 registrations, 2,357 companies

**One-line summary:** Metro Nashville's Registered Professional Contractors register records 8,181 company-by-profession-type rows across 111 profession types, which collapse to 2,357 distinct company name strings - a mean of 3.47 registrations per company (derived), with only 141 companies (5.98 percent, derived) registered under a single profession type - and 5,348 rows (65.37 percent, derived) carry a Nashville address while 8,179 of 8,181 rows record Tennessee as the state.

Machine Readable pulled the full Registered Professional Contractors table from Metro Nashville's ArcGIS service on December 13, 2026; the pulled row count matches the server's own count exactly (8,181). One row is one registration record: a company name, a profession type, and an address with city, state, ZIP, and coordinates. A company registered under several profession types appears once per type, so row counts in this brief are registration counts, not contractor counts. Company identity is the Company_Name string trimmed and uppercased, exactly as recorded with no merging of name variants; if one firm appears under two spellings, it counts as two company strings here, which makes 2,357 an upper bound on distinct firms and 3.47 registrations per company a lower bound. The published service carries no status, issue-date, or expiry field, so nothing in this brief shows which registrations are current or lapsed.

Metro's Department of Codes and Building Safety is responsible for licensing building and trade contractors in Davidson County, and registered contractors are the ones who may apply for building and trade permits through Metro's ePermits system. This register is therefore the who-may-build layer underneath the permit registers this series has already published: building permits issued, building permit applications, and trade permits.

## Registrations, not contractors

The register's 8,181 rows name 2,357 distinct company strings. The median company holds 3 registrations and the mean is 3.47 (derived). Only 141 companies (5.98 percent, derived) hold exactly one profession type; 506 companies hold 5 or more types and 80 hold 10 or more. The largest single company string carries 22 rows, and the top 10 company strings together carry 172 rows (2.10 percent of all registrations, derived), so registration volume is spread across many companies rather than concentrated in a few.

Human scale (derived): the typical registered company in Nashville is not a single-trade shop on paper - it carries about three and a half profession registrations at once, and roughly 1 registration in 1.53 carries a Nashville address.

## Profession types: two large, a long tail

The register records 111 distinct profession types. Ranked by registration rows (basis: all 8,181 rows; share derived):

- General Contractor License: 2,175 rows (26.59 percent).
- State Residential Building: 1,031 rows (12.60 percent).
- State Commercial Building: 359 rows (4.39 percent). State Building Contractor All: 351 rows (4.29 percent). State Commercial Small Building: 324 rows (3.96 percent).
- Alarm Contractor License: 295 rows (3.61 percent). Low Voltage Installation: 283 rows (3.46 percent). State Home Improvement: 275 rows (3.36 percent). Equipment Installation: 260 rows (3.18 percent). Electrical S/M Contractor Lic: 249 rows (3.04 percent).

The top 2 types together hold 3,206 rows (39.19 percent, derived) and the top 10 hold 68.48 percent (derived). Below them the register runs long and thin: 58 of the 111 types carry fewer than 10 rows each, 235 rows in total, down to single-row types such as State Solar Panel Installation and State Tennis Courts (1 row each). Profession labels are the service's own strings, including recorded spellings such as "State Carpentry, Framming And Millwork" (15 rows) and "State Oranmental And Misc. Metal" (6 rows); rankings are by recorded string.

## Geography: a local register

By recorded city string, unmerged (share of all rows derived): Nashville 5,348 rows (65.37 percent), Brentwood 439 (5.37 percent), Goodlettsville 382 (4.67 percent), Antioch 335 (4.09 percent), Madison 326 (3.98 percent), Hermitage 241 (2.95 percent), Old Hickory 205 (2.51 percent), Mt Juliet 130 (1.59 percent), Nolensville 127 (1.55 percent), and Joelton 101 (1.23 percent). The remaining 2,833 rows (34.63 percent, derived) carry a city string other than Nashville. That is a postal-city statement, not a county statement: Antioch, Madison, Hermitage, Old Hickory, Joelton, and Whites Creek are Davidson County communities with their own postal names, and this brief performs no boundary join, so it makes no claim about the share inside Davidson County.

The state field is effectively constant: 8,179 rows record TN and 2 rows record the string TM, both with a Nashville city string. On the register's own terms, then, there is no out-of-state contingent to measure: this is a register of companies with Tennessee addresses, concentrated in Nashville and the communities around it. City strings also carry variants that this brief does not merge: "NASHVILE" on 8 rows, "WHTIES CREEK" on 5 against "WHITES CREEK" on 94, "GOODLETTESVILLE" on 4 against "GOODLETTSVILLE" on 382, and Mt. Juliet under three strings ("MT JULIET" 130, "MT. JULIET" 54, "MOUNT JULIET" 20). ZIP is blank on 111 rows.

## What this might mean

One reading is that Nashville's permitted-work capacity, as registered, sits with multi-credential firms: a register where 94.02 percent of companies (derived) hold more than one profession type, and where general and residential building types hold 39.19 percent of registrations, describes firms set up to pull several kinds of permits under one roof. On that reading, counting rows as contractors would overstate the number of firms by a factor of about 3.5 (derived).

The strongest alternative explanation is register mechanics. Registration may be cheap or bundled relative to the value of being able to pull a permit type when needed, so a company's row count may record optionality rather than active lines of business; the service carries no status or activity field to separate the two, and this brief cannot. A second alternative is name recording: unmerged company strings can split one firm into several, and unmerged city strings split one community into several, so both the company count and the city ranking describe the register's strings as much as the firms and places behind them. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Metro Department of Codes and Building Safety**, which licenses building and trade contractors and runs contractor registration: the lever is publishing a status and renewal/expiry field (and a stable company identifier) in this service, so the register can be read as current firms rather than name strings. Cost class: low-cost operational change. Outcome measure: the fields present and populated in this service on a later pull.
- **Metro Nashville open data program (data.nashville.gov / NashvilleOpenData)**, which publishes this service: the lever is documenting in the service metadata that one row is a company-by-profession registration, that city strings are postal names unmerged, and that no status field is published, so a reader does not treat 8,181 rows as 8,181 contractors. Cost class: low-cost operational change. Outcome measure: the service metadata on a later pull.
- **Metro Council Planning and Zoning Committee**, which oversees the codes and permitting system: the lever is asking Codes how many of the 2,357 company strings hold a current registration, so housing-production discussions use a firm count rather than a registration count. Cost class: low-cost operational change. Outcome measure: the committee record of the request and the figure published in response, checked against this register on a later pull.

## Methods

- Snapshot: Registered Professional Contractors (Registered_Professional_Contractors_view_2, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled December 13, 2026; server count 8,181, pulled rows 8,181. The count verified when this topic was chosen on December 11, 2026 was 8,167, so the register grew by 14 rows in two days (derived from the two counts).
- Unit: one row is one company-by-profession-type registration record. Row counts are not company counts and are not permit counts.
- Company identity: Company_Name trimmed and uppercased, unmerged (2,357 distinct strings). City and state: recorded City/ST strings trimmed and uppercased, unmerged (39 distinct city strings). Profession type: Prof__Type exactly as recorded (111 distinct strings).
- No status, issue, or expiry field exists in the published service; no figure here distinguishes current from lapsed registrations.
- Small counts: profession and city figures are printed with their row counts; 58 profession types carry fewer than 10 rows and are reported as a group with their combined 235 rows, with single-row types named as single rows where they appear.
- Causality: no causal claim is made. The brief describes the register's rows, strings, and shares; it does not attribute registration patterns to firm strategy, market demand, or department practice, because the service records none of those.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/contractors_raw.csv.
