# Changelog

[简体中文](CHANGELOG.zh-CN.md) · **English**

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Complete bilingual coverage and Chinese figures - 2026-12-10

- Completed English versions for all 8 expert packages and all 6 standalone skills: bilingual READMEs, all 14 agent prompts (`agents/*.en.md`), all 20 skill files (`SKILL.en.md`), all 16 framework reference modules, all 6 roundtable disciplinary frames, and all output templates, with one-click Chinese/English switching on every file.
- Rendered Chinese editions of all 4 theory figures (`theory/figures/fig01`–`fig04*.zh-CN.png`) and embedded them in the Chinese theory pages and root README.
- Added Chinese community guides: `CONTRIBUTING.zh-CN.md`, `CODE_OF_CONDUCT.zh-CN.md`, `SECURITY.zh-CN.md` and `CHANGELOG.zh-CN.md`.
- Updated hero banners and the social preview (`assets/hero-*.jpg`, `assets/social-preview.png`) to clean bilingual editions and made the top-level language switch prominent with end-to-end bilingual navigation.

## Minimal redesign and full bilingual edition - 2026-12-09

- Plain, minimal visuals (`assets/DESIGN.md`): text-only hero banners and social previews in Chinese and English (light and dark), no frames, seals or decorative quotations; all images rendered by `scripts/render_visuals.py` (replaces `render_cover.py`).
- Sixteen judgment cards generated from one bilingual source (`cards/cards.json`): judgment, basis, failure condition and research source on each card.
- READMEs rewritten in both languages in plain language, with a 2026 changes-and-evidence section and a short list of key references.
- Author section restored with a lightly retouched black-and-white photo and a corrected description of the author's background; the same correction applied to the main expert's self-introduction.
- Full bilingual documentation: Chinese versions of docs 01–09 (`docs/zh/`), English versions of the evidence tracker, predictions and prompts; Agent Skills install section added to `docs/06-install.md`.
- Unified official asset names (焦虑分离, 核真, 两年后) across pages.

## Reader-facing redesign - 2026-12-08

- Rewrote both READMEs: reader routing, ten judgments with failure conditions, 2026 evidence summary, three-minute start.
- Added `cards/` (16 judgment cards), `evidence/2026.md` (studies mapped to theory IDs, with support/challenge and verification grades), `predictions.md` (public forecasts with falsification conditions), `prompts/` (copy-paste versions of five tools) and `docs/zh/install.md` (Agent Skills install guide).
- Added a code-rendered banner and social preview (`scripts/render_cover.py`, `assets/`).
- Fixed Volume II tables: blank lines between rows prevented 256 rows from rendering as tables on GitHub; `check_theory.py` now rejects blank lines inside tables and checks links in the new pages.
- Generalized the expression guidance in the main expert (module 05 renamed to expression discipline and glossary) and rebuilt the affected packages.

## Learning clocks extension - 2026-10-11

- Added Chinese/English task-level analysis of learning delay, useful-life windows, transfer value, full costs and bounded waiting.
- Added conditional formulas, reproducible thought experiments, opposing branches and a research/refutation protocol; no claim of empirically proven universal laws.
- Connected the extension to P01/P08/P09/P13/P15, section 6.5 and M07 while preserving the five-volume structure and all existing core identifiers and counts.
- Added navigation in both root READMEs and the theory index; existing packaged assets and historical modules remain unchanged.

## Theoretical foundations - 2026-09-22

- Added five Chinese/English volumes: foundations, 128-variable atlas, 64 conditional derivations, eight formal models, and an evidence/identification protocol.
- Added 15 original scholarly references with explicit scope, plus source-family mapping and compatibility notes for earlier formulations.
- Added four original multipanel scientific figures, bilingual captions, editable SVG/PDF and PNG exports, and reproducible plotting code.
- Added a paginated candidate-tuple enumerator and checks for bilingual coverage, links, identifiers and model arithmetic.
- Rewrote the project introduction around concrete research questions.

## [Unreleased]

### Planned

- Module 17 · Work sites and AI (accountability closure applied to concrete roles)
- Module 18 · City and daily life (where AI cannot reach the physical scene)
- Module 19 · Language and expression (who is speaking, once generation is free)
- Module 20 · Institutions and rules (the layer ordinary people actually collide with)

See [docs/08-roadmap.md](docs/08-roadmap.md) for details.

## [1.0.0] - 2026-09-20

First public release. Fourteen installable assets across three layers, plus the full 16-module
knowledge base.

### Added

**Method layer — 16 knowledge modules**

- Core library (5): axioms, theorems and the reasoning chain · the eight-question variable checklist ·
  expression and topic standards · evidence grading and citation boundaries · practitioner profile
- Tool-oriented extensions (7): tools and workflows · content and copy · video production ·
  cross-border and industry · growth and training · diagnosis and knowledge management ·
  industry and investment observation
- Situation-oriented extensions (4): education and learning · relationships and reality ·
  attention and judgement · evidence and facts
- 5 fill-in templates: trend briefing · variable checklist · topic and script card ·
  claim verification sheet · learning diagnosis card

**Role layer — 8 experts and expert teams**

- `ai-sociology` — the main expert, carrying all 16 modules
- `ai-sociology-roundtable` — a 7-agent expert team: one lead plus six disciplinary seats
  (philosophy, human nature, occupation, society, anxiety, physical limits), staged deliberation,
  five preset workflows
- `ai-sociology-variables` — The Variable Bureau
- `ai-sociology-jobs` — The Job Splitter
- `ai-sociology-learn` — The Right Question
- `ai-sociology-verify` — The Verifier
- `ai-sociology-forecast` — Two Years Out
- `ai-sociology-attention` — The Rememberer

**Tool layer — 6 skills**

- `ai-sociology-variable-audit` — Variable Audit
- `ai-sociology-human-position` — Where Humans Stand
- `ai-sociology-human-nature` — Human Constants
- `ai-sociology-social-strata` — Social Stratification
- `ai-sociology-anxiety-decomp` — Anxiety Decomposition
- `ai-sociology-role-scan` — Role Scan

**Engineering**

- `scripts/validate.py` — validates package structure, required fields, YAML parseability, naming
  rules, directory depth, filename encoding and archive integrity
- GitHub Actions workflow running validation on every push and pull request
- Issue and pull request templates
- `dist/` with packaged archives ready to install

### Notes

- The public builds are de-identified: no real names, company information, employment history, local
  paths, internal document names, private links, or client and channel information.
