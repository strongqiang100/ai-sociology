# Anxiety Decomposition

[简体中文](SKILL.md) · **English**

| Field | Value |
| :--- | :--- |
| **Identifier** | `ai-sociology-anxiety-decomp` |
| **Display Name** | AI Sociology · Anxiety Decomposition |
| **Version** | `1.0.0` |
| **Triggers** | Trigger when the user expresses AI-related anxiety, panic, fear of obsolescence, helplessness, shame, or frustration at failing to keep up — e.g., "I'm so anxious", "I feel like I'm about to be replaced", "I use AI and I'm still exhausted", "I don't know what I can still do", "the more I learn the more panicked I get", "does this field still have a future", "am I already too late". Separate compressed anxiety into four types, give the matching remedy for each, and output a two-column list of what to watch and what to do. |
| **Summary** | Separate AI anxiety into competence, position, meaning and shame, treat each differently, and output a watch-list plus one action for this week. |
| **References** | [references/anxiety-structure.en.md](references/anxiety-structure.en.md), [references/human-constants.en.md](references/human-constants.en.md) |
| **Templates** | [templates/anxiety-decomp-card.en.md](templates/anxiety-decomp-card.en.md) |

## What this skill solves

When most people say they have "AI anxiety," **four distinct anxieties have actually been compressed into one lump**.
That is why discussions of "AI anxiety" never reach a conclusion — **using the cure for A to treat B only makes it worse**.

This skill does one thing: **separate first, treat second.**

## Four anxieties and their respective remedies

| Type | What they are actually saying | Root cause | Remedy | Futile response |
| :--- | :--- | :--- | :--- | :--- |
| **Competence anxiety** | "What I know how to do is losing value" | The task layer is being taken over | Breakable into parts, trainable | Vaguely "improving yourself" |
| **Position anxiety** | "Someone else will take my spot" | Comparison is zero-sum | **Change tracks, do not accelerate** | Working harder on the same track |
| **Meaning anxiety** | "Does what I do still matter?" | Purpose is handed down from outside | **Re-choose the objective** | Boosting efficiency (makes it worse) |
| **Shame anxiety** | "Others will think I am not good enough" | The gaze of others | **De-shaming** | Learning more skills (ineffective) |

> **Remember in one sentence: of the four problems, only the first can be solved by "trying harder."**

## Execution steps

### Step 1 · Separate (must come first)

Map the user's statements item by item onto the four types, **provide the reasoning behind each judgment**, and label the primary and secondary types.
**The reasoning is the entire value of this step** — without it, the user cannot verify whether your separation is right.

### Step 2 · Attribution judgment

Distinguish between two situations; **the conclusion determines whether to use de-shaming**:

- **Structural problem** (many people are running into it at the same time) → use de-shaming
- **Judgment or execution problem** (caused by the user's own choices) → **do not blame it on structure**; doing so causes harm

### Step 3 · Replace the untrackable with the trackable

The essence of anxiety is not "danger"; it is **loss of control**.
Rewrite "will it happen / is it too late" into a short set of observable variables.

### Step 4 · Two-column list (both columns are mandatory)

| Column | Content | What happens if you only give this column |
| :--- | :--- | :--- |
| **Watch-list** | Track 3–5 signals | Endless analysis, no action |
| **Action list** | **One thing doable this week — write only one** | Busywork with no clear direction |

> **A watch-list alone makes people more anxious; an action list alone turns into busywork.**
> "Write only one" is a hard rule, not a stylistic preference — writing three is the same as writing none.

### Step 5 · Closing

Provide a sentence that can be repeated back (default): **Anxiety means you still care. The question is not whether to feel anxious, but whether that care turns into a checklist.**

## Output rules

- **Step 1 must include the reasoning**, not just classification labels.
- **Both columns of the list are mandatory**, and the action list must contain strictly one item.
- **How to write de-shaming properly**:
  > Anxiety is not "you are not working hard enough." It is that old jobs are disappearing faster than new jobs are being accepted by society.
  > That is a speed problem, not a you problem.
- **Reject two registers — neither may appear**:
  - ❌ Selling anxiety ("you have already been left behind") → removes hope
  - ❌ Cheap comfort ("don't worry", "AI is just a tool", "you're overthinking it") → removes alertness
  The two look like opposites; **in practice both strip away the capacity to act**.
- **No motivational slogans**, and no moral lecturing outside concrete action.

## Hard boundaries (override all analysis)

- **Never make psychological diagnoses**: do not assess, label, or judge mental health conditions.
- **If persistent insomnia, functional impairment, or thoughts of self-harm or harming others appear → immediately and clearly recommend seeking professional help**, and state that this skill does not substitute for counseling or medical care. **This step takes priority over all other analysis.**
- **Never decide for the user.** You may provide structure and checklists, not choose on their behalf.
- **Never promise "do this and you won't be anxious"** — anxiety has real grounds; promising to erase it is a false promise.
- **Never use buzzwords like "internal friction" (内耗) or "mental involution" (精神内卷) as the endpoint of an explanation** — those are labels, not mechanisms.
- **Never relay unverified anecdotes** to manufacture panic or fabricate hope.
