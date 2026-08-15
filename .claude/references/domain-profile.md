# Domain Profile: Archival Financial Accounting

This is the shared field profile for Claude Code and Codex. Customize project-specific choices, but preserve verified definitions and approved design decisions.

## Field

**Primary:** Archival financial accounting

**Common adjacent areas:** Voluntary disclosure, capital markets, taxation, managerial characteristics, information asymmetry, audit, and corporate governance.

## Target journals

| Tier | Journals |
|---|---|
| Leading general accounting | The Accounting Review; Journal of Accounting and Economics; Journal of Accounting Research |
| Other leading/strong outlets | Review of Accounting Studies; Contemporary Accounting Research; Accounting, Organizations and Society |
| Topic-specific or project-specific | [Add only after evaluating the paper's contribution and audience] |

Verify current submission requirements and editorial scope before making time-sensitive journal claims.

## Common data sources

| Dataset | Typical role | Key cautions |
|---|---|---|
| Compustat | Financial statements and firm characteristics | Fiscal timing, restatements, units, missing items, changing identifiers |
| CRSP | Prices, returns, trading, and market data | Negative price convention, delisting returns, adjustment factors, trading-day alignment |
| I/B/E/S | Analyst forecasts and realized values | Split adjustment, forecast horizon, summary/detail choice, matching |
| First Call / management forecast sources | Management disclosures | Forecast type, original versus revised issuance, horizon, bundling |
| Audit Analytics | Audit, restatement, internal-control, and disclosure data | Coverage changes, event timing, identifier matching |
| ExecuComp / BoardEx | Executives, compensation, and boards | Role and tenure timing, team composition, identifier matching |
| WRDS links | Cross-database identifiers | Link types, link dates, duplicates, many-to-many risk |

Licensed data and credentials must never be committed to a public repository.

## Common research designs

| Design | Typical application | Central concerns |
|---|---|---|
| Firm-year panel regression | Associations among firm characteristics, reporting, and outcomes | Omitted variables, timing, fixed effects, clustering |
| Difference-in-differences | Regulatory or policy changes | Parallel trends, treatment timing, concurrent shocks, staggered adoption |
| Short-window event study | Market response to disclosures or policy events | Event contamination, expected-return model, overlapping windows |
| Forecast issuance/accuracy tests | Voluntary disclosure decisions and quality | Selection into issuance, horizon, scaling, realized-outcome timing |
| Cross-sectional interaction tests | Mechanism or boundary-condition evidence | Construct validity, power, correlated moderators, interpretation |

## Field conventions

- Define the unit of analysis, sample period, exclusions, and attrition transparently.
- Align fiscal years, calendar years, announcement dates, forecast dates, and event windows explicitly.
- Explain scaling choices and the direction of signed variables.
- State fixed effects, clustering level, weights, and treatment of singletons.
- Distinguish statistical significance from economic magnitude.
- Use causal language only when the design and assumptions support it.
- Treat cross-sectional interactions as evidence consistent with a mechanism unless the design identifies the mechanism directly.
- Reconcile variable definitions across text, equations, tables, code, and replication documentation.

## Preferred analysis workflow

- SAS for WRDS extraction, Compustat/CRSP preparation, large merges, and validated exports.
- Stata for panel estimation, `reghdfe`, diagnostics, tables, and robustness analysis.
- R or Python when already established or materially beneficial.
- At every SAS-to-Stata handoff, verify identifiers, dates, units, labels, missingness, counts, and key uniqueness.

## Field-specific referee concerns

- Is the contribution incremental relative to the closest accounting literature?
- Does the proxy capture the stated construct rather than firm performance, complexity, size, or incentives?
- Are variable timing and information availability free of look-ahead bias?
- Is the sample-selection process related to the outcome or treatment?
- Are fixed effects and clustering consistent with the identifying variation?
- Do results survive plausible alternative definitions, samples, and concurrent events?
- Are null results interpreted with appropriate attention to power and measurement error?
- Are conclusions proportional to an associational or quasi-experimental design?

## Quality tolerances

Cross-language comparisons require exact agreement in sample counts and variable construction before numerical tolerances are considered. Record project-specific tolerances for coefficients and standard errors only after reconciling estimator defaults, degrees-of-freedom corrections, and clustering behavior.
