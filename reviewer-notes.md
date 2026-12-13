# Reviewer notes - Nashville Registered Professional Contractors, 2026-12-13

## Thesis (story gate 13.1, recorded before the full analysis run)
Nashville's registered-contractor register counts registrations, not contractors: its rows collapse to far fewer companies because a typical company is registered under several profession types at once, and the register's addresses sit mostly in Nashville with the rest in nearby Tennessee communities.

## Claims most likely to be challenged
- The company count: identity is the Company_Name string trimmed and uppercased, unmerged. Name variants of one firm (punctuation, DBA forms) would split one company into two strings, so the company count is an upper bound on distinct firms and rows-per-company a lower bound. The brief says so.
- "Outside Nashville" is a recorded city-string statement, not a county statement: Antioch, Madison, Hermitage, Old Hickory, Joelton and Whites Creek are Davidson County communities with their own postal city names, and this brief performs no boundary join, so it never claims a Davidson County share.
- The register is a snapshot with no status, issue, or expiry field in the published service: nothing here shows which registrations are current, active, or lapsed, and the brief does not claim otherwise.
- Profession-type labels are the service's own strings (including recorded spellings such as "Framming" and "Oranmental"); rankings are by recorded string.

## Checks that could not be completed
- No join to the building/trade permit registers was performed in this package, so nothing here measures how much permitted work registered companies actually pull. That is the named follow-on, not a finding.
- County of each address was not determined (no boundary join); geography is reported by recorded city/state strings only.

## Surprises
- The state field is effectively constant: every row records TN except a small number recording a variant string, so the out-of-state question the lead posed is answered by the register's own scope - it is a local register.
- Single-profession companies are rare; multi-type registration is the norm.
