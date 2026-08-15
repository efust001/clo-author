---
name: accounting-analysis
description: Create, convert, diagnose, or review empirical accounting research code and workflows in SAS, Stata, R, or Python. Use for WRDS/Compustat/CRSP preparation, merges, sample restrictions, variable construction, panel regressions, event studies, tables, figures, replication checks, and SAS-to-Stata handoffs; do not use when the request is only manuscript prose.
---

# Accounting Analysis

## Prepare before coding

1. Read `AGENTS.md`, `.claude/references/domain-profile.md`, and the current empirical-design memo.
2. Identify input files, output files, identifiers, date variables, units, and expected merge cardinality.
3. State the requested language. Preserve existing language choices unless the user requests conversion.
4. Create a paper-to-code map for outcomes, treatments, controls, fixed effects, clusters, and sample filters.
5. Confirm what can actually be executed in the current environment.

Read `references/stata-standards.md` for Stata work and `references/sas-standards.md` for SAS work.

## Implement reproducibly

- Use a numbered driver and modular scripts under `scripts/<language>/`.
- Use repository-relative paths and untracked local configuration for machine-specific locations.
- Preserve source data and generate new versions of intermediates.
- Assert identifier uniqueness and date ranges at each important boundary.
- Make merge status, duplicate checks, and attrition counts explicit.
- Report both firm-day or firm-year observations and unique firms when relevant.
- Match estimator options, fixed effects, clustering, weights, and singleton treatment to the approved design.
- Generate tables and figures from code; never edit estimates manually.
- Save a concise results summary with specification, sample, coefficient, standard error, clustering, and anomalies.

## Cross-language handoffs

For SAS-to-Stata workflows, document:

- exact handoff dataset and creation script;
- variable names, labels, storage types, formats, and units;
- SAS missing-value handling versus Stata missing values;
- date origins and display formats;
- identifier precision and string encodings;
- observation counts and uniqueness before and after export/import.

Require exact sample-size agreement across implementations. Investigate numerical differences before accepting tolerance-based agreement.

## Review and verification

Check design alignment, syntax, data lineage, merge logic, missingness, sample filters, inference, output reproducibility, and confidentiality. If SAS or Stata is unavailable, label the work as static review and provide the exact user-run commands and expected validation output.
