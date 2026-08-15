# Accounting Language Routing

This project extends the original Claude Code scaffold without replacing its R, Python, or Julia workflows.

For archival financial-accounting tasks:

- Use SAS for WRDS extraction, Compustat/CRSP preparation, large joins, deterministic data construction, validation, and export.
- Use Stata for panel estimation, `reghdfe`, diagnostics, tables, and robustness tests.
- Preserve R, Python, or Julia when already established or explicitly requested.
- Never translate a working pipeline solely for convenience.

When SAS or Stata is selected, the corresponding language standards override R-specific requirements in generic agents or skills:

- `.claude/references/coding-standards-sas.md`
- `.claude/references/coding-standards-stata.md`

In particular, do not require R packages, `here()`, `.rds`, `saveRDS()`, or R function conventions in SAS or Stata programs. Use `scripts/sas/00_master.sas` or `scripts/stata/00_master.do` as the driver template.

SAS and Stata require licensed runtimes. If unavailable, label the work as static review, state what was not executed, and give exact user-run validation steps. Never claim successful execution without runtime evidence.

At SAS-to-Stata handoffs, verify variable names, types, lengths, labels, units, missing values, identifiers, date formats, observation counts, and key uniqueness. Require exact sample-count agreement before accepting numerical tolerances.
