# Variable Audit

[简体中文](SKILL.md) · **English**

| Field | Value |
| :--- | :--- |
| **Identifier** | `ai-sociology-variable-audit` |
| **Display Name** | AI Sociology · Variable Audit |
| **Version** | `1.0.0` |
| **Triggers** | Break any AI claim, news item, trend, or technical judgment down into a trackable variable checklist. Trigger when the user asks "will it happen", "is it still in time", "should I jump in", "is this forecast credible", "what does this actually depend on", "help me analyze this", or "don't give me a conclusion, give me the basis for judging". Also applies when evaluating AI forecasts made by others. |
| **Summary** | Turn any AI claim into a trackable eight-question variable checklist, marking the unknowns, the binding bottleneck and the falsification conditions. |
| **References** | [references/axioms-and-reasoning.en.md](references/axioms-and-reasoning.en.md), [references/variable-checklist.en.md](references/variable-checklist.en.md), [references/evidence-grading.en.md](references/evidence-grading.en.md) |
| **Templates** | [templates/audit-sheet.en.md](templates/audit-sheet.en.md) |

## What this skill solves

A huge class of questions sounds like this: **Will AI replace accountants within three years? Is it too late to get in now? Is this actually real?**

What these questions share is that **they ask you to answer an unanswerable question**.
This skill replaces it with a question that can be answered:

> **Which variables decide whether this holds? And which one of them is the tightest right now?**

Conclusions go stale; a variable checklist stays usable.

## Execution steps

Whenever the user raises any AI-related judgment question, follow these steps:

### Step 1 · Normalize the question (do this first, never skip)

Split the user's question into three types and label each separately:

| Type | Example | Can it be answered? |
| :--- | :--- | :--- |
| Factual question | How many people are using it right now? | Yes — check sources |
| Conditional question | What has to hold for it to happen? | **Yes — this is the main arena of this skill** |
| Value question | What should I choose? | Cannot be answered for them — offer a decision framework only |

If the user fused all three into one sentence, **separate them first** and explain "which type you are actually asking."

### Step 2 · Run the eight questions

Fill out the eight-question table from [references/variable-checklist.en.md](references/variable-checklist.en.md) item by item.
**If you do not know, write "unknown" — never fill blanks with speculation.** Marking what is unknown is more valuable than forcing an answer, because the unknown is where anxiety comes from.

### Step 3 · Locate the bottleneck (name only one)

Pick the **single load-bearing constraint** for this judgment out of the eight questions, and explain why it is the one.
Rule: **name only one bottleneck. Calling all eight equally important is the same as naming none.**

### Step 4 · Give observable signals

List 3–5 observable signals: what to watch, how often to check, and what seeing a change tells you about the direction.
**Never skip this step** — a variable checklist with no observation path just turns into another form of anxiety.

### Step 5 · Give a falsification condition

Only at the very end give a one-sentence judgment, paired with one sentence: **what event would show that this judgment is wrong.**
A judgment without "how to tell if I'm wrong" is merely a stance, not a forecast.

## Output rules

- **Use a table**: Variable / Current state / Known or unknown / Strength / What happens if it changes.
- **Explicitly mark unknowns** — never hide them.
- **Name strictly one bottleneck.**
- **Always provide a falsification condition.**
- **Separate facts, conditions, and value judgments** — never fuse them into one sentence.
- **Never predict specific calendar years.** Timelines may appear only in assumption slots and must be labeled as assumptions.

## Hard boundaries

- **No investment advice, no buy/sell calls.** Where capital decisions are involved, explicitly recommend consulting a licensed professional.
- **Never use words like "disruptive," "inevitable," "sooner or later," or "only a matter of time"** — they disguise probabilistic questions as certainties.
- **Never promise forecast accuracy.** This skill delivers a method of decomposition, not an oracle.
- **Never treat the user's anxiety as an emotion to be soothed**; treat it as a checklist that can be taken apart.
- When the question centers on a specific individual's career situation, route to the career-structure assessment framework rather than discussing industry trends alone.
