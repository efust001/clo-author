# SAS Standards for Archival Accounting Research

## Program structure

- Run from the repository root or set a local, untracked project-root override.
- Use numbered programs such as `00_master.sas`, `10_extract.sas`, `20_prepare.sas`, `30_merge.sas`, and `40_export.sas`.
- Route logs and listings to `quality_reports/logs/` and restore output destinations at the end.
- Use permanent libraries only for authorized local or WRDS locations; never commit credentials or connection details.
- Document inputs, outputs, merge keys, date windows, and expected row counts in every program header.

## Data integrity

- Verify key uniqueness with `PROC SQL` grouped counts or an equivalent check before joining.
- Prefer explicit `PROC SQL` joins when fiscal/calendar timing or nonidentical key names make the relationship clearer.
- For DATA-step merges, sort inputs, declare `IN=` flags, and state expected one-to-one, one-to-many, or many-to-one behavior.
- Count matched and unmatched observations after every consequential merge.
- Check missingness, denominators, date ranges, and impossible values before estimation or export.
- Use `PROC COMPARE` to verify that variables survived a merge or transformation unchanged when appropriate.

## CRSP and Compustat conventions

- Preserve original identifiers and dates; document linked identifiers separately.
- Make fiscal-year-to-calendar-year alignment explicit.
- State how negative CRSP prices, adjustment factors, delisting returns, and trading-day windows are treated.
- Never copy WRDS source extracts or licensed row-level data into Git.

## Stata handoff

- Retain labels, lengths, formats, and units in an export dictionary.
- Check numeric identifier precision and convert identifiers to strings when lossless numeric storage is uncertain.
- Validate observation counts, unique keys, missingness, and representative values before and after import into Stata.
