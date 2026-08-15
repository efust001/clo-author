# Codex Instructions for Clo-Author

## Purpose

This repository is a dual-compatible research scaffold. Preserve the existing Claude Code layer in `CLAUDE.md` and `.claude/`; use this file and `.agents/skills/` as the Codex layer. Shared manuscripts, references, code, data documentation, and quality reports must remain agent-neutral.

The default domain is archival financial accounting. Calibrate research work using `.claude/references/domain-profile.md`, even though that shared profile lives under the legacy Claude directory.

## Start of Every Substantive Task

1. Read this file and the relevant project status in `CLAUDE.md`.
2. Read `.claude/references/domain-profile.md` for field and journal conventions.
3. Inspect only the manuscript sections, strategy memos, code, logs, and supporting documents relevant to the request.
4. For a complex or ambiguous task, propose a plan before changing files.
5. Preserve the user's terminology, variable definitions, sample construction, and empirical design unless the user authorizes a change.

## Sources of Truth

- Manuscript: `paper/main.tex` and files included from `paper/sections/`.
- Bibliography: `Bibliography_base.bib`.
- Empirical design: the latest approved memo in `quality_reports/plans/` or the user's explicit instructions.
- Analysis: driver programs and numbered scripts under `scripts/`.
- Results: generated tables/figures plus a checked `results_summary.md`; never infer results from code alone.
- Project state: `SESSION_REPORT.md` and `MEMORY.md`, when current.

When sources disagree, stop and identify the conflict. Do not silently choose the most convenient version.

## Research Integrity

- Never invent a citation, quotation, coefficient, sample size, test statistic, institutional fact, or data result.
- Clearly distinguish verified evidence, interpretation, proposed language, and unresolved questions.
- Check citations against the source or a reliable bibliographic record before adding them.
- Do not claim that code ran when the required runtime, data, license, or credentials were unavailable.
- Treat simulated referee scores and quality gates as diagnostic aids, not evidence of publishability.
- Require human review before journal submission or external distribution.

## Data and Confidentiality

This repository may be public. Never commit:

- WRDS, CRSP, Compustat, I/B/E/S, Audit Analytics, BoardEx, or other licensed data;
- `.dta`, `.sas7bdat`, extracts, raw downloads, or derived row-level datasets;
- credentials, tokens, connection strings, private paths, confidential referee reports, or coauthor-only materials;
- logs containing credentials, identifying local paths, or restricted output.

Keep raw and cleaned data outside Git. Commit source code, variable dictionaries, synthetic examples, and replication instructions only when authorized.

## Analysis Language Routing

- Use **SAS** for WRDS extraction, large Compustat/CRSP preparation, deterministic data construction, and existing SAS pipelines.
- Use **Stata** for panel regressions, `reghdfe`, sample diagnostics, tables, and existing Stata pipelines.
- Use R or Python when the project already uses them or the user requests them.
- Do not translate a working pipeline to another language merely for convenience.
- When two languages are used, define the handoff dataset, identifiers, units, date conventions, and variable labels explicitly.

Use the `accounting-analysis` skill for empirical code. SAS and Stata are licensed runtimes: if unavailable, perform static review and clearly list the commands the user must run locally.

## Coding Standards

- Use repository-relative paths in committed programs.
- Keep machine-specific paths in untracked local configuration.
- Preserve raw inputs; write new intermediate or final outputs.
- Make merge keys, expected cardinality, filters, and attrition visible.
- Test identifier uniqueness before merges and verify matched/unmatched counts afterward.
- Report observations and unique firms after material sample restrictions.
- State fixed effects, clustering level, and singleton handling with every main specification.
- Put generated tables in `paper/tables/`, figures in `paper/figures/`, and diagnostic reports in `quality_reports/`.
- Never hand-edit a generated table to change an empirical result.

## Writing Standards

- Write precise, restrained academic prose suitable for archival accounting research.
- Preserve the distinction among an indicator, measure, score, construct, and proxy.
- State timing, units, scaling, signs, samples, and reference periods explicitly.
- Align hypotheses, research design, tables, and conclusions; flag inconsistencies.
- Avoid causal language unless the design and maintained assumptions support it.
- Do not overstate null or statistically insignificant results.

Use the `accounting-paper-writing` skill for drafting or revising manuscript text and `accounting-paper-review` for editorial, methods, or pre-submission review.

## Verification

Before completing a change:

1. Inspect the diff for accidental edits and confidential material.
2. Run the narrowest relevant checks available.
3. Compile LaTeX when a buildable manuscript exists.
4. For SAS/Stata changes, run the licensed program when available; otherwise perform static checks and disclose the limitation.
5. Record unresolved assumptions or user-run validation steps in the handoff.

## Code Review Rules

Flag consequential problems, especially:

- changes to sample construction, variable definitions, scaling, timing, or signs without corresponding documentation;
- merge logic without explicit cardinality and post-merge diagnostics;
- fixed effects or clustering inconsistent with the research design;
- use of look-ahead information, post-treatment controls, or inconsistent fiscal/calendar timing;
- results language unsupported by the tables or code;
- committed datasets, secrets, private paths, or licensed source material;
- Claude compatibility broken by unnecessary deletion or rewriting of `.claude/` resources.
