---
name: analyze
description: End-to-end empirical analysis using SAS, Stata, R, Python, or Julia, with data preparation, estimation, diagnostics, publication outputs, results handoff, and independent code review.
argument-hint: "[dataset path or analysis goal] Options: --language [sas|stata|r|python|julia] --dual [lang1,lang2]"
allowed-tools: Read,Grep,Glob,Write,Edit,Bash,Task
---

# Analyze

Implement an approved empirical strategy using the project's established language pipeline. SAS and Stata are first-class choices for archival accounting work.

## 1. Pre-Code Report

Before editing, the Coder must identify:

- strategy memo, domain profile, and paper type;
- selected language and reason;
- runtime/data availability;
- input and output files;
- unit of analysis, sample, identifiers, dates, and merge cardinality;
- outcome, treatment, controls, fixed effects, clustering, and weights;
- variable naming map and required robustness tests.

If the strategy memo is unavailable, proceed only from explicit user instructions and flag the design-alignment limitation.

## 2. Language routing

Read `CLAUDE.md` and use:

- SAS for WRDS extraction, Compustat/CRSP preparation, large joins, validation, and exports;
- Stata for panel estimation, `reghdfe`, diagnostics, tables, and robustness tests;
- R/Python/Julia when established or requested.

Read `.claude/references/coding-standards-<language>.md`. Do not apply R-only rules such as `saveRDS()` to SAS or Stata.

## 3. Data preparation

Dispatch Data-engineer when cleaning or joining is required. Preserve inputs; construct variables from approved definitions; verify key uniqueness; document match rates and attrition; save analysis-ready outputs locally without committing licensed data.

For SAS-to-Stata handoffs, verify types, labels, units, dates, missingness, counts, unique keys, and identifier precision on both sides.

## 4. Main analysis and robustness

Dispatch Coder to implement the approved estimator and every required robustness test. Make the sample, estimator, fixed effects, clustering, weights, and singleton behavior visible. Prevent look-ahead bias and inconsistent fiscal/calendar timing.

## 5. Outputs

Generate:

- tables under `paper/tables/`;
- figures under `paper/figures/`;
- logs and diagnostics under `quality_reports/`;
- a checked `results_summary.md` with coefficients, standard errors, sample sizes, fixed effects, clustering, economic interpretation notes, and anomalies;
- paper-to-code and sample-attrition maps.

Never hand-edit generated empirical results.

## 6. Independent review

Dispatch coder-critic to review design alignment, data lineage, merges, sample construction, timing, inference, reproducibility, output integrity, confidentiality, and language-specific standards. Re-dispatch for critical or major fixes up to three rounds, then escalate unresolved specification problems to the user.

## 7. Runtime boundary

SAS and Stata require licensed runtimes. If unavailable, perform code drafting and static review only. State what was not executed and provide exact user-run checks. Do not claim successful analysis without runtime output.

## Dual-language mode

When `--dual` is requested:

1. Freeze the shared specification and variable map.
2. Implement independently in both languages.
3. Require exact sample counts and variable-construction agreement.
4. Reconcile estimator defaults, degrees-of-freedom corrections, clustering, and missing values.
5. Only then compare coefficients and standard errors using declared tolerances.
6. Save a side-by-side report to `quality_reports/cross_language_comparison.md`.

## Principles

- Reproduce the approved specification; do not guess.
- Show merge, missingness, range, and attrition diagnostics.
- Preserve existing language choices unless conversion is requested.
- Keep licensed data, credentials, and restricted logs out of Git.
- Report execution limitations plainly.
