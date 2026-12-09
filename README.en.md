<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.jpg">
    <img src="assets/hero-en-light.jpg" alt="AI Sociology: watch how AI changes, find where people stand" width="100%">
  </picture>
</p>

<p align="center">
  <a href="README.md"><strong>简体中文</strong></a> · <strong>English</strong>
</p>

<p align="center">
  <a href="#ten-judgments">Ten judgments</a> ·
  <a href="#what-changed-in-2026">What changed in 2026</a> ·
  <a href="#how-to-use-it">How to use it</a> ·
  <a href="#experts-and-skills">Experts and skills</a> ·
  <a href="#about-the-author">About the author</a>
</p>

<p align="center">
  <a href="https://github.com/strongqiang100/ai-sociology/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/strongqiang100/ai-sociology/validate.yml?style=flat-square&label=checks&color=555" alt="checks"></a>
  <a href="https://github.com/strongqiang100/ai-sociology/releases/latest"><img src="https://img.shields.io/github/v/release/strongqiang100/ai-sociology?style=flat-square&color=555" alt="release"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-555?style=flat-square" alt="Agent Skills"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/strongqiang100/ai-sociology?style=flat-square&color=555" alt="MIT"></a>
</p>

AI has made many things faster: a report takes minutes, images are one prompt away, code gets completed for you. For actual people, though, it is rarely that simple. Someone still has to check the report line by line, the time saved fills up with new tasks, and a tool is barely learned before a better one appears.

This project takes those changes apart: what has really become cheaper, where the saved time and money go, which jobs are being split up, and which parts become more valuable. Every judgment states its basis and the conditions under which it does not hold.

| If you care about | Start here |
|:---|:---|
| Being replaced, without knowing exactly what you fear | [Anxiety Decomposition](skills/ai-sociology-anxiety-decomp/README.en.md) → [Role Scan](skills/ai-sociology-role-scan/README.en.md) |
| Finding a first job as a recent graduate | [Judgment 01](cards/README.en.md) · [Evidence tracker](evidence/2026.en.md) |
| Tools changing faster than you can learn them | [Learning Clocks](theory/extensions/learning-clocks.en.md) |
| Using the method inside your own AI assistant | [Copy-paste prompts](prompts/README.en.md) · [Install](docs/06-install.md) |
| Content ideas that do not sell fear | [Sixteen judgment cards](cards/README.en.md) |
| Citing, challenging or extending the framework | [Five volumes](theory/README.md) · [Research protocol](theory/05-research-protocol.en.md) |

## Ten judgments

Each card states three things: the judgment, its basis, and when it fails. The images may be shared freely.

<table>
  <tr>
    <td width="50%"><a href="cards/README.en.md"><img src="cards/img/en/01.jpg" alt="Judgment 01"></a></td>
    <td width="50%"><a href="cards/README.en.md"><img src="cards/img/en/05.jpg" alt="Judgment 05"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="cards/README.en.md"><img src="cards/img/en/08.jpg" alt="Judgment 08"></a></td>
    <td width="50%"><a href="cards/README.en.md"><img src="cards/img/en/13.jpg" alt="Judgment 13"></a></td>
  </tr>
</table>

| | Judgment | When it fails | IDs |
|:---:|:---|:---|:---|
| 01 | **AI squeezes out the first job before it squeezes out the job.** | US data, relative gap; not aggregate unemployment | P13 |
| 02 | **AI does not cut your job. It takes it apart.** | Tasks embedded in sites, relationships or legal accountability | P07 |
| 05 | **Feeling faster is not being faster.** | Greenfield or unfamiliar work may genuinely speed up | P01 · D003 |
| 06 | **Time saved is not necessarily yours.** | When you decide how the saved time is used | P01 |
| 07 | **Cut the unit price of generation by 90%, and the total bill may rise.** | Volume does not grow | M08 |
| 08 | **The smoother AI makes practice, the worse the exam may go.** | Hint-only tutors avoid the harm | 6.5 · M07 |
| 11 | **AI companionship can ease loneliness without solving it.** | Causality is hard to separate | 6.6 |
| 13 | **The more capable the agent, the more valuable whoever can stop it.** | Low-stakes, reversible tasks | P14 · M04 |
| 14 | **A one-person company means one person carries all the risk.** | Platforms, insurance or partners share it | P14 |
| 16 | **AI's pace ultimately waits for the grid.** | Efficiency or distributed energy relaxes the constraint | P15 |

[All sixteen cards with basis and sources](cards/README.en.md)

## What changed in 2026

The clearest change this year is AI moving from answering questions to doing things for people. How the technology changes is one question; who it lands on and what it changes for them is another.

| Change | What is happening | Question it raises | Card |
|:---|:---|:---|:---:|
| Agents | From conversation to multi-step execution: search, call tools, submit results | Once work is delegated, who can stop it | [13](cards/README.en.md) |
| Cheaper inference | Stanford *AI Index 2025*: GPT-3.5-level inference cost fell more than 280-fold between Nov 2022 and Oct 2024 | Lower unit price, not necessarily lower total cost | [07](cards/README.en.md) |
| Open-weight models | DeepSeek, Qwen and others lower the barrier to use | Who gets access to capable models | [12](cards/README.en.md) |
| Embodied AI | Humanoids and robot arms enter factories, warehouses and homes | When off-screen work is affected | [03](cards/README.en.md) |
| AI companionship | Companion apps and devices grow quickly | Supplement or substitute for real relationships | [11](cards/README.en.md) |
| Content labelling | China's labelling measures (Sept 2025), the EU AI Act, C2PA credentials | Whether sources can still be trusted | [15](cards/README.en.md) |
| Compute and power | IEA: data-centre electricity in 2030 roughly double 2024 | Where deployment speed gets stuck | [16](cards/README.en.md) |

Some earlier judgments now have research to compare against:

| Judgment | Research from 2025–2026 | Status |
|:---|:---|:---:|
| First jobs will get harder to find | Stanford, using ADP payroll data: a relative employment gap for young workers in AI-exposed jobs | 🟢 Early support |
| Doing better with a tool is not learning | Wharton field experiment in high-school maths (PNAS) | 🟢 Supported |
| Count saved time net of checking | METR randomized trial | 🟢 Supported |
| Companionship may supplement or substitute | Short-term studies and randomized trials disagree | 🟠 Mixed |
| Automation directly reduces jobs | Some heavy AI adopters report more staff, not fewer | 🔵 Challenged |

We record both support and challenges. [Full evidence table with sources and grades](evidence/2026.en.md) · [Public predictions](predictions.en.md)

## How to use it

**No installation:** open the [copy-paste prompts](prompts/README.en.md) and paste one into any AI.

**In an AI assistant:** the six skills follow the [Agent Skills](https://agentskills.io) open standard.

```bash
git clone https://github.com/strongqiang100/ai-sociology.git
cp -r ai-sociology/skills/* ~/.claude/skills/      # Claude Code
cp -r ai-sociology/skills/* ~/.agents/skills/      # shared directory
```

[Install guide](docs/06-install.md) · [Packaged downloads](https://github.com/strongqiang100/ai-sociology/releases/latest)

Every expert, skill, reference module and template in this repository has a full English version alongside the Chinese edition.

## Experts and skills

| You want to ask | Use |
|:---|:---|
| Will this actually happen? | [Variable Audit](skills/ai-sociology-variable-audit/README.en.md) · [The Variable Bureau](experts/ai-sociology-variables/README.en.md) |
| Is my job safe, and which part gets more valuable? | [Role Scan](skills/ai-sociology-role-scan/README.en.md) · [The Job Splitter](experts/ai-sociology-jobs/README.en.md) |
| What exactly am I anxious about? | [Anxiety Decomposition](skills/ai-sociology-anxiety-decomp/README.en.md) |
| What is left for people? | [Where Humans Stand](skills/ai-sociology-human-position/README.en.md) · [Human Constants](skills/ai-sociology-human-nature/README.en.md) |
| Is this claim worth believing? | [The Verifier](experts/ai-sociology-verify/README.en.md) |
| What happens in two years? | [Two Years Out](experts/ai-sociology-forecast/README.en.md); every forecast says how it could be wrong |
| Stuck while learning; good content leaves no trace | [The Right Question](experts/ai-sociology-learn/README.en.md) · [The Rememberer](experts/ai-sociology-attention/README.en.md) |
| One hard question, several angles | [The Roundtable](experts/ai-sociology-roundtable/README.en.md): philosophy, human nature, work, society, anxiety, limits |
| The full 16-module system in one expert | [AI Sociology](experts/ai-sociology/README.en.md) |

[All experts](docs/03-experts.md) · [All skills](docs/05-skills.md) · [Documentation](docs/README.md)

## The framework

| Volume | Covers |
|:---|:---|
| [I · Foundations](theory/01-foundations.en.md) | Constraints that do not change easily; 16 principles |
| [II · Variable atlas](theory/02-variable-atlas.en.md) | How 128 variables such as time, attention and scarcity are defined and measured |
| [III · Derivation pool](theory/03-derivation-pool.en.md) | Why the same change can lead to opposite outcomes; 64 cards |
| [IV · Games and models](theory/04-games-and-models.en.md) | Eight models you can recompute |
| [V · Research protocol](theory/05-research-protocol.en.md) | How to test, challenge and cite |
| [Extension · Learning Clocks](theory/extensions/learning-clocks.en.md) | What to learn, and how deeply, when tools change faster than you learn |

![Theoretical architecture and variable domains](theory/figures/fig01-framework.png)

## Key references

- Herbert Simon, *Designing Organizations for an Information-Rich World*, 1971: more information makes attention scarcer (P02)
- Brynjolfsson, Chandar, Chen, *Canaries in the Coal Mine?*, Stanford, 2025: AI and entry-level jobs (card 01)
- David Autor et al., *New Frontiers: The Origins and Content of New Work, 1940–2018*: where new jobs come from (card 04)
- Daron Acemoglu and Simon Johnson, *Power and Progress*, 2023: who gains from technology (card 10)
- Hamsa Bastani et al., *Generative AI without guardrails can harm learning*, PNAS, 2025 (card 08)
- METR, randomized trial of AI and experienced developers, 2025 (card 05)
- Arvind Narayanan and Sayash Kapoor, *AI as Normal Technology*, 2025 (card 13)
- Fei Xiaotong, *From the Soil*; Xiang Biao on "the nearby": how relationship networks change (Volume I 6.6)
- Stanford HAI, *AI Index 2025*; International Energy Agency, *Energy and AI*, 2025

Full bibliography: [REFERENCES.md](theory/REFERENCES.md). Research from 2025–2026 and its verification status: [evidence tracker](evidence/2026.en.md).

## About the author

<table>
  <tr>
    <td width="32%" valign="top"><img src="assets/author.jpg" alt="The author" width="100%"></td>
    <td valign="top">

I have worked in cloud computing business development and in product promotion for smart hardware, then spent a long stretch in STEAM education and AI literacy education. Today I mainly work on AI content production and cross-border delivery.

This project grew out of that work. When I see an AI headline or a forecast, I take it apart first: what it depends on, where it gets stuck, who it affects. Then I decide how much to believe it.

Every judgment here says what would show I am wrong. If you see it differently, please say so.

  </td>
  </tr>
</table>

## Contribute

- Found a counterexample, or think a judgment is wrong: [open an issue](https://github.com/strongqiang100/ai-sociology/issues/new/choose)
- Help verify the grade-**B** entries in the evidence table and add sources or DOIs: [evidence tracker](evidence/2026.en.md)
- Guidelines: [CONTRIBUTING.md](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

If you find it useful, a ⭐ helps others find it.

---

<sub>Citation: AI Sociology. (2026). *AI Sociology: Human Finitude, Expanding Generation, and the Reorganization of Social Order*. Cite the relevant section or proposition ID · [CITATION.cff](CITATION.cff) · Text and code under [MIT](LICENSE)</sub>
