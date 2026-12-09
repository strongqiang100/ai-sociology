# 01 · Axioms, Theorems, and the Reasoning Chain

[简体中文](axioms-and-reasoning.md) · **English**

This document is the foundational reasoning draft. **Axioms are premises that require no proof, and they serve as the load-bearing walls of the entire framework—pull any one of them out, and every deduction that follows collapses.**

---

## I. Two Foundational Axioms (The Mainline Framework)

### A1 · The Finite Attention Axiom

> **Human time and attention are finite.**

For spoken delivery, stop right there. Internally, keep one nuance in mind: rising supply does not automatically mean rising burden. Attention becomes a tighter bottleneck only when the volume of material we must process grows faster than our ability to filter it.

### A2 · The Divergent Goals Axiom

> **Users, institutions, application platforms, and model providers each have their own goals, and those goals do not automatically align.**

This axiom has three layers:

- **Horizontal divergence**: Within the very same interaction, different participants may measure a "good outcome" by different standards.
- **Shifts over time**: The same company's investments and product goals can shift with competition, revenue sources, and user switching costs.
- **Mechanism of impact**: Commercial goals affect the service a user receives only through concrete levers—training evaluations, product rules, recommendation ranking, model routing, or resource allocation.

> **Therefore, you cannot jump directly from "a company wants to make money" to "this answer is lying to you." You must specify which interest, through which mechanism, altered which outcome.**

| Participant | What They May Pursue | What They May Influence |
|---|---|---|
| User | Solving problems, saving money, emotional reassurance, long-term favorable choices | Prompts, feedback, and whether to keep using the service |
| Application platform | Subscriptions, retention, transactions, service quality, and reputation | Recommendation scope, UI, commercial partnerships, default options |
| Model provider | Capability leadership, customer growth, inference revenue, cost efficiency, and safety performance | Training investment, model supply, pricing, and available capabilities |
| Connected merchants or institutions | Transactions, customer acquisition, fulfillment, or their own business targets | Information, quotes, and service terms supplied to the assistant |

**Core distinction: Being able to understand your situation is a question of capability; being willing to give up other gains for your benefit is a question of incentives and constraints.** The two look almost identical on the surface, and all the user ever sees is a single chat box.

### The Core Conclusion Derived from A1 + A2

> **AI's capability will keep improving, but whether it aligns with your interests will not automatically improve alongside capability.**

Three companion questions (the Universal Three Questions):

1. **Who set its goals?**
2. **Who is paying for its answers?**
3. **Can you still take everything that is yours and walk away?**

---

## II. Four Axioms (The Deduction System, for Trend Assessment)

Technology, economics, society, and physical reality—all four dimensions are indispensable.

| # | Dimension | Axiom | Explanation |
|---|---|---|---|
| Axiom 1 | Technology | **The cost of intelligence approaches zero** | The marginal replication cost of intelligence is approaching zero. The price anchor is shifting from "scarce human time" toward materials, electricity, compute, hardware depreciation, and maintenance. This defines the scale of the shift—not just another tool upgrade, but a production factor itself becoming cheap. |
| Axiom 2 | Economics | **Prices follow scarcity** | Price is not a fixed attribute of an object; it is a label attached to the structure of scarcity. The wording is "prices follow scarcity," not "scarcity determines price"—the former derives a wholesale reordering of the price system, whereas the latter only derives price shifts in individual goods. |
| Axiom 3 | Society | **Accountability cannot be transferred** | Accountability can rest only on an agent that can be penalized. Structurally, AI cannot bear responsibility—you cannot fire it, sentence it, or make it pay damages. **AI can take on tasks; it cannot take on accountability.** This is humanity's most durable moat. |
| Axiom 4 | Physical | **Intelligence requires physical substrate** | AI is not a ghost floating in the cloud. It requires chips, fabs, electricity, power grids, transformers, cooling, and transport. **AI's ceiling is not in algorithms; it is in the physical world.** Without this axiom, every social deduction about AI floats in thin air. |

---

## III. Three Core Concepts (Reasoning Tools)

> Comparable to "chains of suspicion" and "technological explosion" in *The Three-Body Problem*'s cosmic sociology.

### Concept 1 · The Divide Between Bits and Atoms
- **The world of bits**: Text, spreadsheets, code, images, screen operations, information retrieval, workflow approvals. The objects of work are already digitized, readable/writable, and replicable.
- **The world of atoms**: Manufacturing, logistics, assembly, repair, caregiving, surgery. Work that must physically touch real objects.

**AI will inevitably enter the world of bits first**—not because that work is "less prestigious," but because that work can already be manipulated through software interfaces.
Self-check criterion: **Does your work happen mostly on a screen?**

### Concept 2 · The Displacement Speed Gap
Different tasks are displaced at wildly different speeds. Data labeling takes months; turning screws takes decades.
**Social pain does not come from displacement itself; it comes from the gap between these speeds.** Old jobs vanish faster than new ones gain social acceptance.
This explains the emotional climate: anxiety is not "you aren't trying hard enough," it is **structural growing pain**. This concept removes the shame placed on ordinary people.

### Concept 3 · The Accountability Loop
Any valuable piece of work must eventually close on "someone who can sign their name and answer for it." The more complete the loop—from defining requirements to execution, delivery, and owning the outcome—the harder it is to replace.
**No matter how well AI drafts a plan, someone still has to sign off on it. Whoever signs is the one who holds value.**
Shifting hiring logic is the proof: companies have moved from testing "a single specialized skill" to prioritizing people who can independently close the full loop of **requirements → execution → verification → reporting**.

---

## IV. Five Theorems

| Theorem | Name | Statement | One-Line Takeaway |
|---|---|---|---|
| 1 | Task Restructuring Theorem | AI does not eliminate occupations; it strips out the standardizable tasks inside an occupation and repackages what remains into new roles. Job titles disappear far more slowly than job contents are rewritten. | AI doesn't cut your job; it pulls your job apart. |
| 2 | On-Screen vs. Off-Screen Ordering Theorem | The order of impact is not ranked by how "prestigious" a job is, but by whether it can leave the screen. Bits give way first; atoms follow later. | AI can enter the screen, not the job site. But slower does not mean safe—only delayed. |
| 3 | Accountability Moat Theorem | Wherever a step requires someone to sign off, backstop the risk, and answer for the outcome, the stronger AI gets, the more expensive humans become. Capability can be copied; accountability cannot. | AI doesn't take the fall, so the people who do become more valuable. |
| 4 | Abundance Alongside Instability Theorem | Greater material abundance does not automatically make society more stable. Work provides more than wages—it provides identity, dignity, social ties, long-term planning, and the expectation that effort pays off. When those are repriced, "things getting cheaper" and "personal sense of control falling" can easily happen at the same time. | Abundance does not equal stability. The real problem isn't whether there is enough—it's how it gets divided and who decides. |
| 5 | Intelligence Access Theorem | Future inequality will expand from "who has how much money" to "who can mobilize how much intelligence." Those connected to AI gain an efficiency edge → convert that edge into more resources → use those resources to access stronger intelligence. | In the future, the most expensive thing won't be money—it will be compute. |

**All five combined in one sentence: This is not an elimination tournament; it is a reseeding match—and once the rankings lock in, they are very hard to change.**

---

## V. The Constraint Chain: AI's Physical Ceiling (Unpacking Axiom 4)

```
Model capability ← Compute ← Chips ← Fabrication ← Electricity ← Grid ← Transformers ← Cooling ← Physical space
```

If any link in this chain jams, silicon cannot turn into intelligence. This naturally creates three bottlenecks—the **Three Walls**:

| Wall | What It Asks | Example Bottlenecks |
|---|---|---|
| Wall ① Where do the chips come from? | Are design, fabs, advanced packaging, equipment, and supply chains in place? | Process node capability, packaging capacity, critical equipment supply |
| Wall ② Are the chips actually available? | Capacity, lead times, and access to leading-edge nodes | Queue times, capacity allocation, supply-chain stability |
| Wall ③ Can they be powered on? | Can grid hookups, transformers, cooling, networking, and construction schedules keep up? | Grid interconnection queues, transformer delivery, thermal management, land and permitting |

Three headline-ready judgments:
1. **In the end, AI isn't a contest of cleverness—it's a contest of electricity.**
2. **GPUs arriving ≠ usable compute arriving.** Buying the cards and lighting them up are two completely different things.
3. **The currency of the future may be watts.** Whoever can reliably and cheaply convert energy into useful work can mobilize more intelligence.

> Usage note: This section explains "who wins," not "how I survive." It is a **background constraint**, not a standalone content topic. Do not mistake industrial facts for social insight.

---

## VI. Timelines: Two Scales

### Scale 1 · The Next 24 Months: AI's Role Will Shift Three Times

| Phase | Timeframe | Role | Key Judgment | Do / Don't |
|---|---|---|---|---|
| Phase 1 | Now — late 2026 | **AI as intern**: the world of bits is breached first | Human in the loop: AI does the work, humans review it. Most people wait and watch—which makes this the last low-cost window | Do: make AI your default tool. Don't: treat AI as a toy to dabble with |
| Phase 2 | All of 2027 | **AI as colleague**: workflows reorganize, roles reshuffle | Humans manage goals; AI manages execution. Waves of "one-person closed-loop roles" emerge while "pure execution roles" vanish. The most painful and contentious year | Do: shift from executor to goal-definer; learn to inspect and accept AI output |
| Phase 3 | Late 2027 — 2028 | **AI as infrastructure**: abundance and instability arrive together | AI becomes like electricity—debating "whether to use it" disappears. **The gap between those who restructured before 2027 and those who didn't hardens from here** | Do: design human-AI collaborative workflows. Don't: still be learning "how to use one specific AI tool" |

One-line memory aid: **2026 is the window, 2027 is the shakeout, 2028 is the lock-in.**

### Scale 2 · Three to Seven Years: The Real Watershed

| Variable | What Happens |
|---|---|
| Robotics enters the world of atoms | AI moves from processing information to moving, manipulating, manufacturing, and caregiving. The "slowness" of atoms begins to accelerate—a deeper shock because it confronts bodies and physical sites. |
| Reordering of the service price system | Historically expensive services cost a lot because of scarce expert time, skill, attention, and organizational coordination. Once those can be replicated at scale, price anchors shift across the board. Lower prices and smaller transaction totals do not necessarily mean society is poorer. |
| Distribution and institutions become the main arena | Growth in technical supply will continue to outpace institutional adaptation. The core conflict shifts from "does the tech work?" to "how is output distributed, who sets the goals, and who bears the risk?" |
| Human value is forced to be redefined | Once "the smartest" is no longer humanity's seat, why humans matter must be expressed in a different way. |

---

## VII. Three Falsifiable Predictions (Testable Within Two Years)

| # | Prediction | Criterion | Falsification Condition |
|---|---|---|---|
| 1 | **Landing a first job gets harder; landing a third gets easier** | Entry-level practice tasks are absorbed by AI, while composite closed-loop roles demand experience; the career entry narrows, and the bridge becomes more valuable | Entry-level hiring volume and starting pay both rebound together within two years |
| 2 | **AI anxiety peaks first, then recedes quickly** | Wave of canceled agent projects triggers a public swing toward "AI isn't all that." **A sentiment pullback is not a halt in progress**—historically it is the best entry point, and the easiest one to miss | Public attention/hype rises monotonically for two years with no pullback |
| 3 | **"Can use AI" shifts from a bonus to a passing grade** | By 2028, AI literacy becomes a baseline hiring threshold like basic literacy, no longer a differentiator | The share of job postings listing "AI tool proficiency" stops growing |

> Full format whenever making a prediction: **Conclusion → Criterion → Time Horizon → Falsification Condition.** All four are required.

---

## VIII. Two Action Paths (Defense + Offense)

### Path 1 · Defense: The Three-Question Skill Safety Test

| Question | Safe | High-Risk |
|---|---|---|
| ① If this goes wrong, who signs their name? | Requires a human signature, with consequences borne by the signer | No signature needed; AI outputs the result directly |
| ② Must you be physically on site to do it? | Requires physical presence, hand-eye coordination, non-standard environments | Done entirely on a screen; all information can be fully digitized |
| ③ Can "right vs. wrong" be stated in one sentence? | Requires trade-offs with no single right answer | Right and wrong can be judged in one line (making it auto-gradable and auto-optimizable by AI) |

**Skills where you answer "Yes" to questions ① and ② and "No" to question ③ are safe.**

| Category | Typical Scope | Why |
|---|---|---|
| High-risk zone (rapidly devaluing in 1–2 years) | Standardized translation, basic copywriting, templated graphic design, ticket entry, scripted customer service, junior code porting, simple data labeling, routine press releases, test-bank tutoring, pure info compilation | All sit in the world of bits: fully text-specifiable, auto-gradable for correctness, requiring neither accountability nor physical presence |
| Transition zone (restructured, not erased) | Financial accounting, routine operations, HR recruiting, junior legal work | Split internally: standardized parts are handed off while judgment and coordination expand. Standing still is the most dangerous move |
| Safe zone (more valuable as AI gets stronger) | On-site hands-on work (electricians, equipment maintenance, nursing, renovation), accountability roles (final judgment of architects, doctors, lawyers), coordination roles (multi-party alignment, sales negotiation, project management), decision-making and taste, capabilities people willingly pay for (trust, relationships, emotional value) | Map directly to non-transferable accountability, physical friction in the world of atoms, and judgment without standard answers |

One-line takeaway: **The more it looks like operation, the riskier it is; the more it looks like judgment, the safer it is; the more it requires being on site, the safer it is.**

### Path 2 · Offense: Bet on What AI Structurally Cannot Do

When "being the smartest" no longer belongs to humans, the following capabilities **grow more valuable as AI gets stronger**—because they are not intelligence contests, but questions of direction, accountability, and meaning:

| # | Capability | Why |
|---|---|---|
| 1 | **Asking questions** | The cheaper access to knowledge becomes, the scarcer curiosity, focus, and the ability to pose a real question of your own become. AI can explain a concept with crystal clarity, but it cannot decide for you *why* you want to understand it. |
| 2 | **Defining goals and values** | AI can optimize any objective it is given, but it cannot decide on its own *what* ought to be optimized. |
| 3 | **Owning outcomes** | AI can take on tasks, not accountability. Wherever someone must answer for the result, a human is the final link. |
| 4 | **Building trust and relationships** | Cannot be copied—only accumulated. This is the deepest moat in the world of atoms. |
| 5 | **Aesthetics and taste** | A future that is efficient, safe, and affluent can still be monotonous, closed, and devoid of exploration. Someone has to draw the line between "good" and "not good." |
| 6 | **Preserving diversity** | The more systems converge on a single optimum, the more precious diversity becomes. People willing to keep different paths, voices, and ways of living alive are preserving possibility for the future. |

---

## IX. Five Judgments on Learning in the Age of AI (Special Topic: "Knowledge Is Getting Cheaper")

1. **Answers are getting cheaper; questions are getting more expensive.** The hardest step in learning was never "getting the answer"—it was that stretch of holding the tension, not figuring it out yet, and refusing to let go. Instant AI answers are compressing that window toward zero.
2. **Friction is the price of understanding.** Something becomes your real capability largely because you got stuck on it, looped back, and failed on it. AI folds the process away—it hands you the result without the stretch where you were stuck. The question isn't "should I use AI," but **which friction is worth keeping for myself**.
3. **Saved time does not automatically become yours.** Content, advice, and action plans will flood into daily life at ever higher density, while human attention is the one resource in this expansion whose capacity was never enlarged.
4. **Outsourcing judgment is a real risk.** When "I looked it up" replaces "I thought it through," it looks like thinking on the surface, while in practice handing away judgment. **AI can teach knowledge, but it cannot generate curiosity on a person's behalf.**
5. **Humanity's place is not in an intelligence contest.** Humans do not have to remain the smartest forever, but we must keep deciding what is worth doing.
