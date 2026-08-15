# Using Clo-Author with Codex

Clo-Author supports Codex alongside the original Claude Code workflow.

## First use

1. Open the repository as the active project.
2. Ask Codex to read `AGENTS.md`, `CLAUDE.md`, and `.claude/references/domain-profile.md`.
3. Describe the paper, current stage, and requested task.
4. For empirical work, identify the language and the relevant driver program or dataset documentation.

Example:

> Read the project instructions and help me plan an archival financial-accounting paper about managerial ability and voluntary disclosure. Do not change files until I approve the plan.

For an existing paper:

> Read the current manuscript, latest strategy memo, and results summary. Check whether the hypotheses, variable definitions, regression specifications, and table notes are aligned. Report issues before editing.

## Codex skills

Repository-scoped skills live in `.agents/skills/`:

- `accounting-research`: project setup, literature mapping, theory, hypotheses, and research design.
- `accounting-analysis`: SAS, Stata, R, or Python empirical workflows.
- `accounting-paper-writing`: manuscript drafting and targeted revision.
- `accounting-paper-review`: editorial, domain, methods, and pre-submission review.

Codex may select a skill automatically. You can also request one explicitly by name.

## Claude compatibility

`CLAUDE.md` and `.claude/` remain intact for Claude Code. Shared research artifacts remain in `paper/`, `scripts/`, `quality_reports/`, `templates/`, and `Bibliography_base.bib`. Avoid maintaining separate Claude and Codex copies of the manuscript or empirical results.

## SAS and Stata

Starter drivers are provided at:

- `scripts/sas/00_master.sas`
- `scripts/stata/00_master.do`

Run them from the repository root. SAS and Stata require separately licensed installations. When those runtimes are unavailable, Codex can still draft and statically review the programs but must not claim successful execution.

## Confidentiality

Do not add licensed datasets, confidential manuscripts, credentials, or coauthor-only materials to a public repository. The `.gitignore` is a safeguard, not a substitute for checking staged changes.
