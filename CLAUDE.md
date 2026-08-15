# CLAUDE.MD -- Archival Accounting Research with Claude Code

<!--
HOW TO USE: Replace project-specific placeholders before beginning a paper.
Claude Code uses this file; Codex uses AGENTS.md. Both agents share the same
manuscript, bibliography, analysis code, and field profile.
-->

**Project:** [YOUR PROJECT NAME]
**Institution:** [YOUR INSTITUTION]
**Field:** Archival Financial Accounting
**Primary languages:** SAS and Stata; R and Python supported when appropriate
**Branch:** main

---

## Dual-Agent Compatibility

- Preserve `AGENTS.md` and `.agents/skills/` for Codex.
- Preserve this file and `.claude/` for Claude Code.
- Keep substantive research artifacts agent-neutral and shared.
- Use `.claude/references/domain-profile.md` as the shared accounting field profile.
- Do not create separate Claude and Codex versions of the manuscript or empirical results.

---

## Core Principles

- **Plan first** -- save approved non-trivial plans to `quality_reports/plans/`.
- **Verify after** -- compile, run, or statically validate relevant outputs at the end of each task.
- **Single source of truth** -- `paper/main.tex` and included sections are authoritative.
- **Evidence boundary** -- never invent citations, coefficients, sample sizes, or institutional facts.
- **Design alignment** -- hypotheses, measures, timing, code, tables, and conclusions must agree.
- **Human review** -- no agent-generated output proceeds to external distribution without review.

---

## Getting Started

1. Fill in the project placeholders in this file.
2. Update `.claude/references/domain-profile.md` only when project-specific choices differ from the accounting defaults.
3. Use `/discover interview [topic]` or `/new-project [topic]` for the original Claude workflow.
4. Identify the main empirical language and the SAS-to-Stata handoff, if any.
5. Use `/accounting-analyze` for SAS or Stata work; retain `/analyze` for established R, Python, or Julia workflows.

---

## Folder Structure

```text
[YOUR-PROJECT]/
├── AGENTS.md                    # Codex instructions
├── CODEX.md                     # Codex quick start
├── CLAUDE.md                    # Claude Code instructions
├── .agents/skills/              # Codex repository skills
├── .claude/                     # Claude agents, skills, rules, hooks
├── Bibliography_base.bib        # Central bibliography
├── paper/                       # Manuscript source of truth
│   ├── main.tex
│   ├── sections/
│   ├── figures/
│   ├── tables/
│   ├── talks/
│   ├── supplementary/
│   └── replication/
├── data/                        # Local raw/cleaned data; generally untracked
├── scripts/
│   ├── sas/                     # WRDS, preparation, joins, exports
│   ├── stata/                   # Panel estimation, diagnostics, tables
│   └── R/                       # Optional R analysis
├── quality_reports/             # Plans, reviews, diagnostics, logs
├── explorations/                # Research sandbox
├── templates/                   # Shared templates
└── master_supporting_docs/      # Source documentation
```

---

## Analysis Language Routing

- **SAS:** WRDS extraction, Compustat/CRSP preparation, large merges, validation, and export.
- **Stata:** panel regressions, `reghdfe`, sample checks, tables, and robustness tests.
- **R/Python:** use when the project already relies on them or the task benefits materially.
- Never translate a working pipeline solely for agent convenience.
- Document identifiers, units, dates, formats, missing values, and counts at every language handoff.

Starter drivers:

```text
scripts/sas/00_master.sas
scripts/stata/00_master.do
```

---

## Confidentiality

Assume the repository may be public. Never commit licensed row-level data, `.dta` or `.sas7bdat` datasets, WRDS credentials, private paths, confidential reports, or coauthor-only materials. Commit code, documentation, synthetic examples, and authorized replication materials only.

---

## Commands

```bash
# Paper compilation
cd paper && latexmk main.tex

# Talk compilation
cd paper/talks && latexmk talk.tex

# Agent-neutral scaffold validation
python scripts/validate_scaffold.py
```

SAS and Stata programs require separately licensed runtimes. If a runtime is unavailable, report a static review rather than claiming execution.

---

## Claude Skills Quick Reference

| Command | What It Does |
|---|---|
| `/new-project [topic]` | Full pipeline: idea to paper |
| `/discover [mode] [topic]` | Interview, literature, data, and ideation |
| `/strategize [mode] [question]` | Identification, pre-analysis plan, or theory |
| `/accounting-analyze [dataset]` | End-to-end SAS, Stata, or SAS-to-Stata accounting analysis |
| `/analyze [dataset]` | Original R, Python, or Julia analysis workflow |
| `/write [section]` | Draft and revise manuscript sections |
| `/review [file/--flag]` | Paper, code, methods, or peer review |
| `/revise [report]` | Classify and address reviewer comments |
| `/talk [mode] [format]` | Create, audit, or compile presentations |
| `/submit [mode]` | Journal targeting, package, audit, and final gate |
| `/checkpoint [--flag]` | Save a session handoff |

---

## Output Organization

Output organization: by-script

- Tables: `paper/tables/<script-or-purpose>/`
- Figures: `paper/figures/<script-or-purpose>/`
- Logs and diagnostics: `quality_reports/logs/`
- Checked results handoff: `results_summary.md` in the relevant analysis output area

---

## Current Project State

| Component | File | Status | Description |
|---|---|---|---|
| Paper | `paper/main.tex` | [draft/submitted/R&R] | [Brief description] |
| SAS preparation | `scripts/sas/` | [not started/in progress/complete] | [Description] |
| Stata analysis | `scripts/stata/` | [not started/in progress/complete] | [Description] |
| Replication | `paper/replication/` | [not started/ready] | [Deposit status] |
