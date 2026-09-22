# Write Strict README Skill

<p align="right"><strong>English</strong> | <a href="README_zh.md">简体中文</a></p>

This repository is the Git-backed source mirror for a strict README-writing skill. It helps create, revise, split, and audit GitHub-ready README pairs: an English `README.md`, a complete Simplified Chinese `README_zh.md`, language switch links, clickable evidence indexes, reproducibility handoff sections, and final Markdown validation checks.

Repository documentation belongs here. Lean installed runtime copies should contain only the files required by the skill itself.

## Table Of Contents

- [Purpose](#purpose)
- [Repository Map](#repository-map)
- [How To Use The Skill](#how-to-use-the-skill)
- [Core Contracts](#core-contracts)
- [Reference Index](#reference-index)
- [Script Index](#script-index)
- [Expected Outputs](#expected-outputs)
- [Validation Commands](#validation-commands)
- [Maintenance Notes](#maintenance-notes)

## Purpose

Use this skill when a repository README must become a durable navigation page rather than a loose introduction or changelog. It is designed for research/code repositories that need bilingual documentation, artifact links, validation commands, figure/table/report indexes, claim boundaries, and GitHub-safe Markdown rendering.

## Repository Map

| Path | Role |
|---|---|
| [`SKILL.md`](SKILL.md) | Skill entry point, trigger description, required reference route, workflow, hard rules, and validation commands |
| [`references/strict-readme-contract.md`](references/strict-readme-contract.md) | Normative README structure, bilingual split, link, math, evidence, figure, and final audit contract |
| [`scripts/audit_readme_language_balance.py`](scripts/audit_readme_language_balance.py) | Lightweight post-generation language-balance gate for README pairs |
| [`agents/openai.yaml`](agents/openai.yaml) | UI-facing skill metadata |
| [`README.md`](README.md) | English repository navigation |
| [`README_zh.md`](README_zh.md) | Simplified Chinese repository navigation |

## How To Use The Skill

1. Read [`SKILL.md`](SKILL.md).
2. Before editing README files, load [`references/strict-readme-contract.md`](references/strict-readme-contract.md).
3. Find README files with both tracked-file and full-filesystem searches.
4. Preserve existing evidence, commands, figures, reports, risks, missing-output notes, and cleanup notes.
5. Produce `README.md` as the English primary page and `README_zh.md` as a complete Chinese mirror unless the user specifies a different boundary.
6. Run the final checks before claiming README work is complete.

## Core Contracts

- README files are navigation pages, not changelog dumps.
- `README_zh.md` must match the English README in substance; it must not be a short summary.
- Language switch links must appear immediately under the H1 in both files.
- Important paths in indexes must be clickable relative Markdown links.
- Existing claims, commands, risk notes, and evidence paths must be preserved unless the user explicitly removes them.
- GitHub-rendering hazards such as unsupported math macros must be fixed.
- Public README files must not expose local absolute paths, provider/vendor names, assistant-brand names, or app-specific environment details unless explicitly in scope.
- Chinese README pages may keep bilingual technical terms, filenames, commands, and artifact paths, but must not leave long English-only paragraphs or English-only table rows.
- Subfolder README files are in scope when the requested boundary includes them.
- Final response after a requested push must verify branch state, commit, push, and remote alignment.

## Reference Index

| Reference | Load When |
|---|---|
| [`references/strict-readme-contract.md`](references/strict-readme-contract.md) | Creating, rewriting, splitting, auditing, or validating README files |

## Script Index

| Script | Purpose |
|---|---|
| [`scripts/audit_readme_language_balance.py`](scripts/audit_readme_language_balance.py) | Audits `README.md` / `README_zh.md` pairs for long wrong-language prose without rewriting correct bilingual terms, filenames, commands, or paths |

## Expected Outputs

For each handled README scope:

| Output | Requirement |
|---|---|
| `README.md` | English primary GitHub page with navigation, evidence links, validation commands, and claim boundaries |
| `README_zh.md` | Complete Simplified Chinese mirror with equal substance and matching commands/links |
| Clickable indexes | Relative links for reports, figures, tables, manifests, validation logs, and important docs |
| Final audit evidence | `git diff --check`, README discovery commands, language switch checks, forbidden macro checks, public hygiene checks, language-balance gate, and UTF-8 Chinese content check |

## Validation Commands

```powershell
python <skill-creator>/scripts/quick_validate.py <skill-folder>
git ls-files '*README*.md'
rg --files --no-ignore -g 'README*.md'
git diff --check
$badMath = 'operator' + 'name|' + 'The following macros' + ' are not allowed'
rg -n $badMath (git ls-files '*README*.md')
$publicLeak = 'C:' + '\\\\Users|\\.' + 'co' + 'dex|Cla' + 'ude|Anth' + 'ropic|Chat' + 'GPT|Open' + 'AI|Co' + 'dex'
rg -n $publicLeak (git ls-files '*README*.md')
python <skill-folder>/scripts/audit_readme_language_balance.py README.md README_zh.md
```

For the final `rg` commands, exit code `1` with no output is a clean no-match result.

## Maintenance Notes

- Keep the installed runtime copy free of `.git`, README files, and `__pycache__`.
- Keep repository documentation in this Git mirror.
- Update `README.md` and `README_zh.md` together when `SKILL.md` or [`references/strict-readme-contract.md`](references/strict-readme-contract.md) changes materially.
- Do not name runtime references `README*`: the clean deployment intentionally removes repository README files and matching names. Treat deployment as incomplete when `SKILL.md` references a local file absent from the runtime copy; after every sync, compare the complete allowed file set and contents because a pollution-only check cannot detect missing references.
- Before pushing, read `README_zh.md` back as UTF-8 and check that Chinese text is real text, not replacement characters.
