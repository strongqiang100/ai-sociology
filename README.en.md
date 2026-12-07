<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="AI Sociology: where humans stand as AI scales" width="100%">
  </picture>
</p>

<h3 align="center">Watch how AI changes. Find where people stand.</h3>

<p align="center">
When generation becomes almost free, how are human time, work, relationships and dignity repriced?<br>
A framework that <b>publicly tracks where it is right and wrong</b>, plus 14 experts and skills you can load into an AI assistant.
</p>

<p align="center">
  <a href="#-ten-judgments-for-2026">Ten judgments</a> ·
  <a href="evidence/2026.md">2026 evidence tracker (zh)</a> ·
  <a href="#-get-started-in-three-minutes">Get started</a> ·
  <a href="theory/README.md">Five volumes</a> ·
  <a href="README.md">中文</a>
</p>

<p align="center">
  <a href="https://github.com/strongqiang100/ai-sociology/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/strongqiang100/ai-sociology/validate.yml?style=flat-square&label=checks" alt="checks"></a>
  <a href="https://github.com/strongqiang100/ai-sociology/releases/latest"><img src="https://img.shields.io/github/v/release/strongqiang100/ai-sociology?style=flat-square" alt="release"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-1F2A44?style=flat-square" alt="Agent Skills"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/strongqiang100/ai-sociology?style=flat-square" alt="MIT"></a>
</p>

---

A report takes minutes to write, yet someone still has to check it line by line. Time saved at work is quickly refilled with new tasks. A new tool is barely learned before an easier one appears.

**Production gets faster; life does not automatically follow.** This project asks who ends up with the time, money and opportunity that AI saves, and who decides.

## 🧭 Where to start

| If you are… | Start here |
|---|---|
| Worried about being replaced but unsure what you fear | [Anxiety decomposition](skills/ai-sociology-anxiety-decomp) → [Role scan](skills/ai-sociology-role-scan) |
| Feeling that every tool you learn is obsolete | [Learning clocks](theory/extensions/learning-clocks.en.md) |
| Wanting to load the method into your assistant | [Install](docs/06-install.md) |
| Researching, citing or challenging the framework | [Five volumes](theory/README.md) · [Research protocol](theory/05-research-protocol.en.md) |

## 💡 Ten judgments for 2026

Each judgment states when it fails and links to a theory identifier. **They are judgments, not laws.**

| # | Judgment | Fails when | IDs |
|---|---|---|---|
| 1 | AI squeezes out the *first* job more than the job itself | US payroll evidence is relative and may not transfer; entry-level hiring recovers | P13 |
| 2 | Feeling faster is not being faster | Greenfield or unfamiliar work can genuinely speed up | P01 · D003 |
| 3 | Smooth AI practice can mean worse exam results | Tools that give hints rather than answers removed the harm in one trial | 6.5 · M07 |
| 4 | Companionship can relieve loneliness without curing it | Causality is hard to identify; lonely people use more | 6.6 |
| 5 | A one-person company concentrates all the risk in one person | Platforms, insurance or stable clients share the risk | P14 |
| 6 | The more capable the agent, the more valuable whoever can stop it | Low-stakes, reversible tasks need little oversight | P14 · M04 |
| 7 | As content gets cheap, provenance gets valuable | Labels can be stripped; trust may move to relationships instead | P10 |
| 8 | AI's pace ultimately waits for the grid | Efficiency gains or distributed energy relax the constraint | P15 |
| 9 | Not keeping up with tools may not be your fault | Mature, stable tool domains | Learning clocks |
| 10 | Halving labor per task can cut, keep or double total hours | Saturated demand or no price pass-through | M05 · Fig. 2 |

Full cards with sources (Chinese): [cards/README.md](cards/README.md)

## ⚡ Get started in three minutes

Skills follow the [Agent Skills](https://agentskills.io) open standard:

```bash
git clone https://github.com/strongqiang100/ai-sociology.git
cp -r ai-sociology/skills/* ~/.claude/skills/      # Claude Code
cp -r ai-sociology/skills/* ~/.agents/skills/      # shared directory
```

No installation needed to read: everything is plain Markdown. Copy-paste prompts (Chinese): [prompts/README.md](prompts/README.md).

## 🗺️ Theory

![Theoretical architecture and variable domains](theory/figures/fig01-framework.png)

| Volume | Question |
|---|---|
| [I · Foundations](theory/01-foundations.en.md) | Which constraints persist? Sixteen principles |
| [II · Variable atlas](theory/02-variable-atlas.en.md) | How are 128 variables defined and measured? |
| [III · Derivation pool](theory/03-derivation-pool.en.md) | Why can the same change produce opposite outcomes? 64 cards |
| [IV · Games and models](theory/04-games-and-models.en.md) | Eight reproducible models |
| [V · Research protocol](theory/05-research-protocol.en.md) | How to test, challenge and cite |
| [Extension · Learning clocks](theory/extensions/learning-clocks.en.md) | What to learn when tools change faster than people |

## 🧪 What makes it different

- Every forecast states how it could be wrong.
- Six kinds of statement are kept apart: definition, constraint, regularity, hypothesis, model, normative judgment.
- No fear-selling, no comfort-selling. Structural change is not recast as personal failure.
- Support and challenges are both recorded in the [evidence tracker](evidence/2026.md).

## 🤝 Contribute

[Open an issue](https://github.com/strongqiang100/ai-sociology/issues/new/choose) · [CONTRIBUTING.md](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

If this framework helped you think something through, **a ⭐ helps others find it**.

---

<sub>Citation: AI Sociology. (2026). *AI Sociology: Human Finitude, Expanding Generation, and the Reorganization of Social Order*. Cite the relevant section or proposition ID · [CITATION.cff](CITATION.cff) · [MIT](LICENSE) · Banner [rendered from code](scripts/render_cover.py)</sub>
