# Coding Standards: Stata

These standards apply to Stata code produced or reviewed in this repository.

## Runtime and structure

- Target Stata 18 unless the project specifies another version.
- Start drivers with `version 18.0`, `clear all`, `set more off`, and `set varabbrev off`.
- Use numbered programs and a master driver under `scripts/stata/`.
- Run from the repository root; use relative paths in committed code.
- Keep machine-specific paths in an untracked local configuration.
- Open a named log under `quality_reports/logs/` and close it cleanly.

## Data integrity

- Preserve original data; save new versioned intermediates.
- Use `isid` or `duplicates report` to verify merge keys.
- State the expected `merge` cardinality and inspect `_merge` before filtering.
- Use `assert`, `count if`, and `summarize, detail` for ranges, missingness, denominators, and dates.
- Treat extended missing values explicitly; use `missing()` or nonmissing conditions.
- Report observations and unique firms after material sample restrictions.
- Verify identifier precision, string encodings, and date formats at cross-language handoffs.

## Estimation and output

- For `reghdfe`, state absorbed fixed effects, clustering, weights, sample, and singleton handling.
- Match clustering to the research design and flag few-cluster concerns.
- Make base categories and interactions explicit.
- Store estimates and generate tables programmatically.
- Never hand-edit a generated coefficient or standard error.

## Repository safety

- Commit `.do` and `.ado` source files when authorized.
- Do not commit `.dta`, `.ster`, `.smcl`, `.gph`, licensed data, credentials, or private paths.
