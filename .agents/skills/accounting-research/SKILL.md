---
name: accounting-research
description: Plan and develop archival financial-accounting research projects, including research questions, literature maps, theoretical channels, hypotheses, construct definitions, samples, and empirical designs. Use for new paper setup, contribution assessment, accounting research strategy, or alignment among theory, measures, and tests; do not use for running the empirical code or merely polishing prose.
---

# Accounting Research

## Establish context

1. Read `AGENTS.md`, `CLAUDE.md`, and `.claude/references/domain-profile.md`.
2. Inspect the latest relevant plan, manuscript sections, variable definitions, and cited sources.
3. Ask only for missing choices that materially change the design.
4. Separate the user's established decisions from proposed alternatives.

## Build the research specification

Define and keep aligned:

- research question and unit of analysis;
- economic or behavioral mechanism;
- construct, operational measure, and timing for each variable;
- hypotheses, including the predicted sign and boundary conditions;
- sample period, population, exclusions, and data sources;
- identification strategy and maintained assumptions;
- fixed effects, clustering, and inference;
- main, cross-sectional, mechanism, and robustness tests;
- expected contribution relative to verified prior literature.

For archival designs, explicitly map fiscal time, calendar time, announcement dates, forecast dates, and event windows. Flag look-ahead bias, post-treatment controls, endogenous sample selection, and overlapping constructs.

## Produce durable artifacts

When the user requests implementation, write an approved specification or plan under `quality_reports/plans/`. Include:

1. decision summary;
2. construct-to-variable map;
3. sample construction and attrition plan;
4. equation-level specifications;
5. assumptions and threats;
6. planned tables and figures;
7. unresolved decisions.

Do not fabricate literature support. Verify citations before adding them to `Bibliography_base.bib`.

## Handoff

Hand empirical implementation to `accounting-analysis`; hand manuscript drafting to `accounting-paper-writing`; use `accounting-paper-review` for an independent stress test.
