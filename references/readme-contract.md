# Strict README Contract

Use this reference whenever creating, rewriting, splitting, or auditing README files.

## Table Of Contents

- [Output Layout](#output-layout)
- [Language Switch](#language-switch)
- [Preserve Existing Content](#preserve-existing-content)
- [Root README Minimum Sections](#root-readme-minimum-sections)
- [GitHub Link Rules](#github-link-rules)
- [Markdown Math Rules](#markdown-math-rules)
- [README Content Requirements From Reproducible Research Workflows](#readme-content-requirements-from-reproducible-research-workflows)
- [Figure And Artifact Notes](#figure-and-artifact-notes)
- [Chinese Mirror Requirements](#chinese-mirror-requirements)
- [Language Balance Gate](#language-balance-gate)
- [Final Audit Checklist](#final-audit-checklist)

## Output Layout

For every directory that has a `README.md`:

| File | Required role |
| --- | --- |
| `README.md` | English primary GitHub page |
| `README_zh.md` | Complete Chinese mirror of the same substance |

Do not create extra user-facing skill docs. In project repos, create README pairs only where README files already exist or where the user asks for a new README.

## Language Switch

Put the switch immediately under the H1:

English page:

```md
# Project Title

<p align="right">
  <strong>English</strong> | <a href="README_zh.md">Chinese</a>
</p>
```

Chinese page:

```md
# 项目标题 (Project Title)

<p align="right">
  <a href="README.md">English</a> | <strong>中文</strong>
</p>
```

For subfolders, the same-folder link is still `README.md` / `README_zh.md`.

## Preserve Existing Content

Before rewriting:

1. Read the existing `README.md`.
2. Copy its content into `README_zh.md` if no Chinese mirror exists.
3. If `README_zh.md` already exists, merge rather than overwrite.
4. Preserve every existing evidence path, command, figure reference, gate result, warning, risk note, missing-output note, and cleanup note.

Allowed changes:

- Translate/reorganize.
- Add missing sections.
- Convert code-style paths into links.
- Fix broken math or GitHub rendering.

Not allowed:

- Delete old evidence just because it is verbose.
- Omit subfolder READMEs.
- Replace a detailed Chinese README with a short summary.

## Root README Minimum Sections

Root README pairs must cover these sections unless genuinely not applicable:

1. Direct conclusion.
2. Fast reading index.
3. Repository map.
4. Next long-goal or current execution boundary.
5. Current evidence index.
6. Model/project scope.
7. Main formulas or design logic when relevant.
8. Validation logic, tolerances, and gates.
9. Numerical summary or result summary.
10. Figure index and figure QA.
11. Table/report/manifest index.
12. Reproduce environment.
13. Re-run or validation commands.
14. Claim boundaries.
15. Missing outputs.
16. Cleanup and Git ignore notes.

For smaller subfolder READMEs, include the subset that applies: scope, provenance, generated files, validation summary, artifacts, next boundary, and links back to root or parent docs.

## GitHub Link Rules

Every important index entry should be a clickable relative link:

```md
[`docs/formula_to_code_mapping.md`](docs/formula_to_code_mapping.md)
[`docs/Dataset & Figure generationPLAN/00_INDEX.md`](<docs/Dataset & Figure generationPLAN/00_INDEX.md>)
[`outputs/run_manual_v1/figures/`](outputs/run_manual_v1/figures/)
```

Rules:

- Use relative links, not absolute local paths and not `file://`.
- For public repositories, do not expose local absolute paths, provider/vendor names, assistant-brand names, or app-specific environment details unless the repository is explicitly about that integration.
- For paths with spaces, wrap the target in angle brackets.
- Keep raw ignored paths as code text if they are intentionally unavailable in Git.
- Do not leave a "fast reading index" as plain code paths.

## Markdown Math Rules

Use GitHub/renderer-safe math:

- Prefer `\mathrm{Tr}` over the unsupported operator-name macro form.
- Avoid macros known to be unsupported by the target renderer.
- Keep display equations in `$$ ... $$`.
- Keep table cells ASCII-safe; do not put LaTeX formulas inside table cells.
- If a screenshot shows "macros are not allowed", search the README pair and remove the offending macro everywhere.

## README Content Requirements From Reproducible Research Workflows

Carry over these requirements from `ieee-rl-reproducible-training`:

- README is a navigation page, not only an introduction or changelog.
- State direct conclusion and evidence tier.
- State what the run proves and does not prove.
- Link reports, figures, tables, code, configs, runs, validation logs, manifests, and missing-output notes.
- State environment and solver status.
- State seeds, metrics, thresholds, gates, and project-defined success criteria.
- Include figure index, figure quality evidence, and missing figure/table notes.
- Include risk boundaries, warnings, excluded runs, and next steps.
- Do not write vague status text such as "looks good" without artifact paths and verification evidence.

Scope guard:

- If the project is non-RL, affine-only, DL-only, or paper-style numerical reproduction, do not impose RL-only artifacts such as TensorBoard, reward, episodes, policy mode, train/eval rollouts, alpha/lambda traces, or feasible-rate metrics unless the project explicitly defines them.

## Figure And Artifact Notes

README must answer collaborator questions without chat context:

- Which PNG/PDF/SVG files exist.
- Which figure format should be used for slides.
- Which figures are diagnostic only.
- Which lines/bounds can be exceeded and why.
- Which outputs are committed despite broad `.gitignore` rules.
- Which files are intentionally ignored, such as raw data, logs, and bulky solver caches.
- Where figure QA and manifests live.

Project-001 Fig.6/Fig.7 lessons that must generalize into future figure READMEs:

- Fig.6/Fig. 6-style profiles: if a figure contains an inner-approximation bound and an exact oracle, state exactly which curve the bound constrains. Example: blue SPIA bounds constrain only the red SPIA profile; a green exact-oracle curve may lie outside because it is solved on the individual-level LP feasible region.
- Fig.7/Fig. 7-style timing: if a timing figure claims population-size scaling, verify and state that the x-axis is a true N-sweep, not a service-date runtime table reused as a proxy.
- If a figure replaces a visually convenient center line with a certified boundary, state the certification path and the artifact that records it.
- If both Matplotlib and Pillow renderers exist, say which one is primary and why the backup is retained.

Example wording for ignored run folders:

```md
Although `.gitignore` keeps `outputs/run_*/` ignored for future bulky run folders, the listed figures, tables, reports, gates, and manifests were explicitly tracked and pushed. Raw inputs, stdout/stderr logs, and bulky per-date solver caches remain local.
```

## Chinese Mirror Requirements

`README_zh.md` must be Chinese-first but technically complete.

Required qualities:

- Core terms are bilingual on first mention: `结构保持内近似 (Structure-Preserving Inner Approximation, SPIA)`.
- Do not translate away filenames, commands, or artifact paths.
- Do not leave long English-only paragraphs or English-only table rows in `README_zh.md`; translate the explanatory content and keep only terms, abbreviations, filenames, commands, and paths in English where needed.
- Keep all sections that exist in English unless a section is truly not applicable.
- Preserve precise claim boundaries.
- Include the same re-run and validation commands as the English README.
- Include the same explanation of figure risks and Git visibility.

Common failure to avoid:

- English README says manual_v1 tables/figures are visible, but Chinese README omits it.
- English README has full validation commands, but Chinese README only has `test_altaha_core.py`.
- English README has `Next Long-Goal Boundary`, but Chinese README has no equivalent, or the reverse.

## Language Balance Gate

Run the bundled audit script after generating or revising a README pair:

```powershell
python <skill-folder>\scripts\audit_readme_language_balance.py README.md README_zh.md
```

The gate is intentionally conservative. It ignores fenced code blocks, inline code, links, URLs, and HTML tags. It flags:

- Chinese README table rows that are English-only and long enough to be real prose.
- Chinese README paragraphs that are long English-only prose.
- English README lines that contain long Chinese body text.

Treat findings as review blockers, not automatic rewrite instructions. Fix only the flagged prose/table cells, and preserve correct bilingual technical terms, abbreviations, commands, filenames, and artifact paths.

## Final Audit Checklist

Before final response:

1. `git ls-files '*README*.md'` and `rg --files --no-ignore -g 'README*.md'` show every intended README pair, including tracked files under ignored run folders.
2. Every `README.md` has a right-aligned link to `README_zh.md`.
3. Every `README_zh.md` has a right-aligned link to `README.md`.
4. English primary README files have no Chinese body text when pure English is required.
5. No README contains unsupported operator-name math macros.
6. Fast reading index and evidence index entries are clickable relative links.
7. Paths with spaces use angle-bracket link targets.
8. Chinese mirrors contain the same major sections and practical commands as English pages.
9. `git diff --check` passes.
10. Public README hygiene check has no local absolute path, provider/vendor name, assistant-brand name, or app-specific environment leak unless explicitly in scope.
11. Language-balance gate passes for each generated or edited README pair.
12. No-match `rg` checks are treated correctly: exit code 1 with no output means the forbidden pattern was not found.
13. If the user asked to push, verify branch state, commit intentionally, push, then confirm `origin/main...main = 0 0` or the relevant branch equivalent.
