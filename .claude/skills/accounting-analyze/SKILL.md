---
name: accounting-analyze
description: End-to-end archival accounting analysis using SAS and Stata, with WRDS/Compustat/CRSP preparation, validated language handoffs, panel estimation, diagnostics, publication outputs, results summaries, and independent code review.
argument-hint: "[dataset path or analysis goal] Options: --language [sas|stata] --dual [sas,stata]"
allowed-tools: Read,Grep,Glob,Write,Edit,Bash,Task
---

# Accounting Analyze

Use this skill for SAS, Stata, or combined SAS-to-Stata empirical workflows. Use the original `/analyze` skill for established R, Python, or Julia pipelines.

## 1. Pre-Code Report

Before editing, identify:

- strategy memo and accounting domain profile;
- selected language and runtime availability;
- inputs, outputs, unit of analysis, sample period, identifiers, and dates;
- expected merge cardinality and handoff datasets;
- outcome, treatment, controls, fixed effects, clustering, and weights;
- variable naming map and required robustness tests.

If the approved design is unavailable, proceed only from explicit user instructions and flag the limitation.

## 2. Language routing

- SAS: WRDS extraction, Compustat/CRSP preparation, large joins, validation, and export.
- Stata: panel estimation, `reghdfe`, diagnostics, tables, and robustness tests.

Read `.claude/references/coding-standards-sas.md` or `.claude/references/coding-standards-stata.md`. Use the matching master driver in `scripts/`.

## 3. Data preparation

Dispatch Data-engineer when cleaning or joining is required. Preserve inputs, construct variables from approved definitions, verify key uniqueness, document match rates, and report observations plus unique firms after material restrictions. Keep licensed data outside Git.

For SAS-to-Stata handoffs, verify types, labels, units, dates, missingness, counts, unique keys, encodings, and identifier precision on both sides.

## 4. Analysis and outputs

Dispatch Coder to implement the approved estimator and robustness tests. Make the sample, fixed effects, clustering, weights, and singleton behavior visible. Generate tables under `paper/tables/`, figures under `paper/figures/`, and diagnostics under `quality_reports/`.

Produce a checked `results_summary.md` with coefficients, standard errors, sample sizes, inference details, economic-interpretation notes, anomalies, a paper-to-code map, and sample attrition. Never hand-edit generated empirical results.

## 5. Independent review

Dispatch coder-critic to review design alignment, data lineage, merges, sample construction, information timing, inference, reproducibility, output integrity, confidentiality, and the selected language standards. Resolve critical or major issues before handoff.

## Runtime boundary

If SAS or Stata is unavailable, draft or statically review code only. State what was not executed and provide exact user-run checks. Do not claim successful analysis without runtime output.

## Dual SAS/Stata mode

1. Freeze the shared specification and variable map.
2. Define the SAS-created handoff dataset and Stata import checks.
3. Require exact sample counts and key uniqueness.
4. Reconcile missing values, dates, types, estimator defaults, degrees-of-freedom corrections, and clustering.
5. Compare coefficients and standard errors only after construction and samples agree.
6. Save the comparison to `quality_reports/cross_language_comparison.md`.
