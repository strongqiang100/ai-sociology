# AI Sociology · Variable Audit

[简体中文](README.md) · **English**

Turn any AI claim, news item, trend, or technical forecast into a trackable eight-question variable checklist — explicitly marking what is unknown, naming the single binding bottleneck, listing observable signals, and stating a falsification condition.

## Question it answers

"Will this actually happen? Is it too late to get in? Does this AI forecast hold up? Which variables actually decide whether it works?"

## When to use

Use when the user asks a judgment question about AI trends, industry shifts, technical adoption, or someone else's forecast, and wants verifiable reasoning instead of an opinion. If the core question is about a specific person's job safety, hand off to Role Scan.

## Core steps

1. **Normalize the question**: separate factual, conditional, and value questions fused into one sentence, and anchor on the conditional question.
2. **Run the eight questions**: work through resources, bottlenecks, access, replaced tasks, new scarcities, institutional response, risk bearers, and scalability; mark unknowns as "unknown" instead of guessing.
3. **Locate the single bottleneck**: pick strictly one load-bearing constraint out of the eight and explain why it binds.
4. **Give observable signals**: list 3–5 signals (what to watch, how often to check, what movement means).
5. **State the judgment and falsification condition**: give a verdict only at the end, paired with what evidence would prove it wrong.

## Output format

Uses the [Variable Audit Checklist](templates/audit-sheet.en.md): verbatim claim, question-normalization table, eight-question variable table (status / known vs. unknown / strength / impact of change), single binding bottleneck, 3–5 observable signals, verdict with time horizon and falsification condition, four-level evidence tags, and boundary notice.

## Files in this package

- Procedure: [SKILL.en.md](SKILL.en.md) ([简体中文](SKILL.md))
- References:
  - [references/axioms-and-reasoning.en.md](references/axioms-and-reasoning.en.md) — 01 · Axioms, theorems, and reasoning chain
  - [references/variable-checklist.en.md](references/variable-checklist.en.md) — 02 · The eight variable questions
  - [references/evidence-grading.en.md](references/evidence-grading.en.md) — 04 · Evidence grading and citation limits
- Templates:
  - [templates/audit-sheet.en.md](templates/audit-sheet.en.md) — Variable Audit Checklist

## Quick install

```bash
cp -r skills/ai-sociology-variable-audit ~/.claude/skills/
```

For full installation steps and other clients, see the [Installation Guide](../../docs/06-install.md).
