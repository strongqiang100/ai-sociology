# Copy-paste prompts: no installation, just paste

[中文](README.md) · [← Home](../README.en.md) · [Install the full version](../docs/06-install.md)

Copy any of the prompts below into ChatGPT, Claude, Gemini, DeepSeek, Kimi or Qwen, then replace the text in square brackets with your own situation.

These are condensed versions. The full versions (with knowledge bases and templates) are in [skills/](../skills) and [experts/](../experts).

---

## 1. Role Scan: will AI replace my job?

```text
Please analyze my job using the "AI Sociology · Role Scan" method.

My role: [job title]
What I actually do each day: [be as specific as possible, e.g. "organizing customer follow-up call notes," not "customer maintenance"]
Industry and market: [industry, domestic/overseas]

Please output in this order:
1. Break the job into a numbered list of tasks.
2. Assign each task to one of three layers: the task layer (what exactly is done), the relationship layer (who it is done with) and the responsibility layer (who answers when something goes wrong). Calculate the share of each layer.
3. Score four dimensions from 0 to 5 each, with reasons: writability (can it be fully written down as steps), signability (does a person need to bear the consequences), presence (does it require being physically there) and relationality (does it depend on long-term trust).
4. Decide whether the job falls in the safe zone, the false-safe zone (high only on presence, low on everything else) or the high-risk zone.
5. Point out the parts of this job that will actually become more valuable. Do not skip this step.
6. Give one main path, then one sentence on "what would mean this judgment needs to change."

Requirements: use tables; make no promises about job security; do not present structural change as a sign that I am not trying hard enough; any hiring data must cite its source and year, and if it cannot be found, write "to be verified."
```

## 2. Anxiety Decomposition: what am I actually anxious about?

```text
Please use the "AI Sociology · Anxiety Decomposition" method to help me take apart my anxiety about AI.

My situation: [describe what you are worried about; the more specific, the better]

Please distinguish four kinds of anxiety, each with a different remedy:
- Competence anxiety (what I know is no longer worth anything) → break it down and retrain
- Position anxiety (I will be pushed out) → change tracks rather than pushing harder on the same one
- Meaning anxiety (what I do no longer matters) → choose new goals; becoming more efficient actually makes it worse
- Shame anxiety (others will think I have failed) → remove the stigma; learning more skills does not help

Output:
1. Which kinds my anxiety belongs to, and how much weight each carries.
2. Which part is a real cost and which part comes from incomplete information.
3. Which variables each kind of anxiety depends on, and whether I can observe those variables.
4. One small action I can take today.

Requirements: neither reassure nor frighten me; if I mention persistent insomnia, being unable to function normally or thoughts of harming myself, recommend professional help first.
```

## 3. Variable Audit: will this really happen?

```text
Please analyze this AI news item or claim using the "AI Sociology · Variable Audit" method:

[paste the news, product description or someone's prediction]

Please answer the eight questions one by one:
1. What resources does it depend on?
2. Where is the bottleneck?
3. Who can get access, and who cannot?
4. Which specific tasks does it replace?
5. What new scarcities does it create?
6. How will institutions respond?
7. Who bears the risk?
8. Which parts can be engineered and scaled?

Finally, output:
- Known variables, unknown variables, and the real bottleneck for this judgment.
- One testable judgment: a criterion (what would count as it holding), a time scale and a falsification condition (what would show the judgment is wrong).

Requirements: do not take sides; avoid words like "disrupt," "inevitable" or "just a matter of time"; tag each key judgment with [fact], [mechanism], [secondhand] or [assumption].
```

## 4. Claim check: is this claim worth trusting?

```text
Please check this claim using the six-step method of "AI Sociology · The Verifier":

[paste the claim, text from a screenshot or a passage from an article]

Six steps:
1. Who said it? What is their position?
2. Is it a fact or a judgment?
3. Where is the original source?
4. What do the numbers count? What are the definitions, sample and time period?
5. Are there counterexamples?
6. If it is wrong, who gets hurt?

Output: an evidence grade (cite directly / cite with qualifications / treat only as opinion / do not cite), plus one version of the claim that is safe to repeat.

Requirements: "cannot be found" does not mean "false"; it can only lower the grade; give no professional conclusions on medical, legal or investment matters.
```

## 5. Learning Clocks: is this new tool worth learning in depth?

```text
Please use the "AI Sociology · Learning Clocks" method to help me decide whether to learn this in depth: [tool or skill name]

My situation:
- The specific task I want to learn it for: [task]
- How I do this task now without it: [baseline]
- Estimated days to learn it well enough: [days]
- How long I think its advantage will last: [days, or "unsure"]

Please estimate:
1. Useful window W = days the advantage lasts − days needed to learn it.
2. How much I save or earn per day within the window (in the same unit).
3. What I can take with me if I switch tools later (data, tests, workflows, judgment).
4. Compare four strategies: learn in depth, learn just enough, use an off-the-shelf solution, wait for a limited time (state a review date).

Requirements: give ranges for unknown parameters rather than inventing precise numbers; time already spent is not a reason to keep learning; record interest and personal meaning separately rather than forcing them into money.
```

---

These prompts are released under the MIT license; feel free to modify and share them. If one helped you think something through, come back and [give us a star](https://github.com/strongqiang100/ai-sociology).
