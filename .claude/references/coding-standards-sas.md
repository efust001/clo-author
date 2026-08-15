# Coding Standards: SAS

These standards apply to SAS code produced or reviewed in this repository.

## Runtime and structure

- Use numbered programs and a master driver under `scripts/sas/`.
- Run from the repository root or load an untracked local configuration.
- Use relative paths in committed programs.
- Route logs to `quality_reports/logs/` and restore destinations at the end.
- Document inputs, outputs, keys, dates, sample windows, and expected counts in the header.
- Never commit WRDS credentials or machine-specific connection details.

## Data integrity

- Preserve source datasets and write new intermediates.
- Verify key uniqueness with `PROC SQL` grouped counts or an equivalent check before joins.
- Prefer explicit `PROC SQL` joins when fiscal/calendar timing or nonidentical keys require clarity.
- For DATA-step merges, sort inputs, use `IN=` flags, and state expected cardinality.
- Report matched and unmatched observations after consequential joins.
- Check missingness, denominators, ranges, date alignment, and impossible values.
- Use `PROC COMPARE` when variables should survive a merge or transformation unchanged.

## CRSP, Compustat, and export

- Preserve original identifiers and dates; document linked identifiers separately.
- Make fiscal-year-to-calendar-year alignment explicit.
- State treatment of negative CRSP prices, adjustment factors, delisting returns, and trading-day windows when relevant.
- At Stata handoff, verify types, lengths, labels, formats, units, missingness, counts, key uniqueness, identifier precision, and date conversion.

## Repository safety

- Commit `.sas` source files and documentation when authorized.
- Do not commit `.sas7bdat`, catalogs, indexes, transport files, licensed data, credentials, or restricted logs.
