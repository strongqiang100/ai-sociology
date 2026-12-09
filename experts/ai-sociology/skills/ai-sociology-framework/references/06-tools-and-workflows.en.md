# 06 · Tools and Workflows Handbook

[简体中文](06_工具与工作流分册.md) · **English**

> **Connection to the core thesis**: Efficiency gains from tools do not distribute themselves evenly. **Those who can tap into strong enough intelligence capture the edge first, then convert that edge into more resources** (Theorem 5 · Intelligence Access Theorem).
> So this handbook does not ask "which tool is best?" It asks "**who is using it, who isn't connected yet, and how does the gap widen?**"

---

## I. Judging Whether a Tool Is Worth Adopting (Six Questions)

| # | Question | Disqualifying Signal |
|---|---|---|
| 1 | **Which specific step** does it replace? | Can't name one concrete step = a toy |
| 2 | How long until it finishes the job the first time? | Can't complete one full run within half a day = onboarding cost is too high |
| 3 | How much weekly upkeep does it take? | Needs nonstop prompt tweaking or data feeding = hidden cost |
| 4 | How much human review does the output need? | Review time ≥ doing it by hand = wasted effort |
| 5 | If it raises prices, shuts down, or degrades tomorrow, what does switching cost? | Data can't be exported, workflow is locked in = high risk |
| 6 | How do you do this today without it, and how big is the gap? | Barely any difference = not needed |

## II. Full Cost (Six Items—the Last Four Are the Ones People Miss)

Subscription fee + learning time + maintenance time + review time + rework from errors + **exit cost**

> The real cost of most "time-saving tools" hides in the last four items. **Exit cost is the most expensive—and almost nobody calculates it.**

## III. Breaking Down a Workflow: Check Three Attributes per Step

| Attribute | Test | Meaning |
|---|---|---|
| Can it be fully written down? | Specifiable in text with fixed steps | Yes → hand off to AI first |
| Who bears the cost of an error? | Requires human sign-off and accountability | Yes → a human must stay in the loop (maps to Axiom 3) |
| Must someone be physically on site? | Requires physical presence in a non-standard environment | Yes → AI can only handle prep work (maps to Axiom 4) |

**Sequencing rule**: Automate the step that is **high-frequency + low-risk + verifiable** first. If step one fails, nothing downstream will move.

## IV. Standing Up an Agent Skeleton (When You Plan to Reuse a Workflow Long-Term)

1. **Write acceptance criteria first**, prompts second. If you can't state what "done" looks like, your prompt won't hold up.
2. **Put constraints in the system prompt, not ad-hoc reminders.** Ad-hoc rules drift away as the conversation grows.
3. **Separate memory into layers**: in-session context / long-term preferences / project facts—store all three separately instead of dumping them into one pile.
4. **Working once ≠ working every time.** Right after the first clean run, add edge cases, failure examples, and retry rules.
5. **Keep an exit path**: prompts and data must stay portable so the workflow is never welded to a single vendor.

## V. Three-Tier Verdict Rules

| Verdict | Trigger Conditions |
|---|---|
| **Adopt now** | Cleanly replaces one high-frequency step; first full run works within an hour; clear exit path |
| **Watch for 3 months** | Right direction, still immature; needs ongoing data feeding to pay off; exit path unclear |
| **Skip** | Can't name which step it replaces; review time ≥ manual time; no exit path |

## VI. Three Common Misjudgments

| Misjudgment | How It Shows Up | Fix |
|---|---|---|
| Tool-first thinking | Browsing tools first, then wondering what to use them for | Break down the workflow first, then look for tools |
| All-at-once overhaul | Trying to replace the entire workflow in one shot | Change one step at a time; run it for a week before touching the next |
| Ignoring review time | Assuming AI output is ready to ship as-is | Always count verification time in the total cost |

## VII. One Line Back to the Mainline

**Tools do not flatten the gap between people—they speed up how fast that gap cashes out.** When judging whether a tool is worth adopting, the ultimate question is: **who** did it let pull ahead first, and **who** is still standing on the sidelines?
