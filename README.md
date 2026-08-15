# Clo-Author

A dual-compatible research scaffold for empirical academic work with **Claude Code** and **OpenAI Codex**. This fork is configured for archival financial-accounting research and supports SAS, Stata, R, and Python workflows.

The original Clo-Author project was created by [Hugo Sant'Anna](https://hsantanna.org) as a Claude Code scaffold for empirical economics research. The upstream guide remains available at [hugosantanna.github.io/clo-author](https://hugosantanna.github.io/clo-author/).

## Choose an agent

### Codex

Open this repository as the active project, then ask:

> Read `AGENTS.md`, `CLAUDE.md`, and `.claude/references/domain-profile.md`. Help me set up an archival accounting research project on [TOPIC]. Plan first and do not change files until I approve the plan.

See [CODEX.md](CODEX.md) for the Codex workflow and repository-scoped skills.

### Claude Code

```bash
claude
```

Then ask:

> I am starting a research project on [TOPIC]. Read `CLAUDE.md` and help me set up.

The original `.claude/` skills, agents, rules, and hooks are preserved. The additional `/accounting-analyze` skill adds SAS and Stata without replacing the original `/analyze` workflow.

## Shared research structure

```text
├── AGENTS.md                     # Codex repository instructions
├── CODEX.md                      # Codex quick start
├── CLAUDE.md                     # Claude Code project instructions
├── .agents/skills/               # Codex research skills
├── .claude/                      # Claude skills, agents, rules, and hooks
├── Bibliography_base.bib         # Central bibliography
├── paper/                        # LaTeX manuscript, tables, figures, talks
├── data/                         # Local data locations; row-level data ignored
├── scripts/
│   ├── sas/                      # SAS drivers and programs
│   ├── stata/                    # Stata drivers and do-files
│   └── R/                        # R programs
├── quality_reports/              # Plans, reviews, diagnostics, session logs
├── explorations/                 # Research sandbox
├── templates/                    # Shared research templates
└── master_supporting_docs/       # Supporting documentation
```

The manuscript, bibliography, analysis code, and checked results are shared. Do not maintain separate Claude and Codex copies of substantive research artifacts.

## Codex research skills

| Skill | Purpose |
|---|---|
| `accounting-research` | Research questions, literature mapping, mechanisms, hypotheses, constructs, and empirical design |
| `accounting-analysis` | SAS, Stata, R, and Python data preparation, estimation, diagnostics, and replication |
| `accounting-paper-writing` | Manuscript drafting and targeted academic revision |
| `accounting-paper-review` | Editorial, accounting-domain, methods, and pre-submission review |

## SAS and Stata

Starter drivers are included:

```text
scripts/sas/00_master.sas
scripts/stata/00_master.do
```

Run the drivers from the repository root. SAS and Stata require separately licensed installations. The repository can store and review source programs but does not distribute either application or any licensed research data.

Recommended division of work:

- SAS: WRDS extraction, Compustat/CRSP preparation, large joins, validation, and Stata handoff.
- Stata: panel regressions, `reghdfe`, sample diagnostics, tables, and robustness analysis.
- R/Python: supported when already used by the project or selected for a specific task.

## Research safeguards

This repository may be public. Do not commit:

- licensed WRDS, CRSP, Compustat, I/B/E/S, Audit Analytics, or similar datasets;
- `.dta`, `.sas7bdat`, raw extracts, or row-level derived datasets;
- credentials, connection strings, confidential referee reports, or coauthor-only materials;
- logs containing restricted output or identifying private paths.

The `.gitignore` provides a baseline safeguard. Always inspect staged changes before publishing them.

## Validation

Run the agent-neutral checks with:

```bash
python scripts/validate_scaffold.py
```

The validation checks Codex skill metadata, required compatibility files, and tracked dataset extensions. GitHub Actions runs the same check on pull requests. SAS and Stata execution must be performed in appropriately licensed environments.

## Paper and dashboard commands

```bash
# Compile manuscript
cd paper && latexmk main.tex

# Generate project dashboard
python scripts/generate_dashboard.py

# Generate a detailed report
python scripts/generate_html_report.py quality-gate quality_reports/<report>.md
```

## Human review remains required

Agent-produced literature maps, research designs, code, drafts, simulated referee reports, and quality scores require human review. They do not establish citation accuracy, empirical validity, or journal publishability without verification.

## License and origin

MIT License. Original Clo-Author maintained by [Hugo Sant'Anna](https://hsantanna.org) at UAB.
