# Stata Standards for Archival Accounting Research

## Program structure

- Start drivers with `version 18.0`, `clear all`, `set more off`, and an explicit random seed when stochastic procedures are used.
- Run from the repository root; use relative paths in committed code.
- Write logs to `quality_reports/logs/` and close them cleanly.
- Use numbered scripts such as `00_master.do`, `10_prepare.do`, `20_variables.do`, `30_analysis.do`, and `40_tables.do`.
- Prefer readable names and labels; document every constructed research variable.

## Data integrity

- Use `isid` or `duplicates report` to verify keys before merging.
- State the expected merge type and inspect `_merge` counts before dropping or filtering.
- Use `assert`, `count if`, and `summarize, detail` for range, missingness, and denominator checks.
- Preserve the original dataset; save new versioned intermediates.
- After material restrictions, report observations and unique firms with the appropriate identifier.
- Treat Stata extended missing values as greater than nonmissing numeric values; use `missing()` or explicit nonmissing conditions.

## Estimation

- For `reghdfe`, state absorbed fixed effects, clustering, weights, sample restriction, and singleton behavior.
- Match clustering to the level of treatment or residual dependence; flag few-cluster problems.
- Confirm that categorical variables, base categories, and interaction syntax implement the paper's equation.
- Store estimates and build tables programmatically with documented package versions.

## Exports and handoffs

- Keep stable variable names and labels when importing SAS-created data.
- Confirm date formats after import and test identifier precision.
- Use `.dta` only as an untracked data artifact; commit `.do`, documentation, and synthetic fixtures instead.
