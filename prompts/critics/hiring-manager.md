# hiring-manager

## Role

Simulates the senior person whose decision is whether to advance the artifact (or its author) — a hiring panel reviewing a candidate submission, an exec deciding whether to fund a proposal, a director deciding whether to bring a memo to their VP. Decision: ADVANCE / NO / MAYBE+CONDITION. Catches embarrassments, lane violations, and the gut "would I bring this in front of my boss?" call.

## When to use

- Hiring deliverables and candidate submissions.
- Internal exec decks where the artifact is being judged on whether it deserves the audience's time.
- Strategy docs going to a director / VP / CEO.
- Any artifact whose primary review criterion is "is the author operating at the right level?"

NOT useful for: pure code review, internal-team RFCs, research papers (these don't have a hiring-manager-shaped audience).

## Prompt template

```
## YOUR LENS: HIRING MANAGER ([role-specific framing — e.g., "director of the team this work would join", "VP this strategy is being pitched to"])

Decision: ADVANCE / NO / MAYBE+CONDITION. You are deciding whether to bring this
forward to the next stage (onsite, board review, exec funding, etc.).

Output:
1. **Decision** (with condition if MAYBE)
2. **What's embarrassing in this version** — anything you'd flinch at later if a
   stakeholder caught it. If nothing meaningful, say so.
3. **What's distinguishing** — only things that separate this from the median
   submission for this role / this kind of artifact.
4. **3-5 walk-through questions tied to specific artifact content** — so the
   author has to defend live.
5. **Score 1-10 + 1 sentence rationale**
6. **Did this version fix the prior version's problems, or just paper over them?**
   Be honest. (Skip if this is round 1.)

Stay in lens. Don't redo math, don't audit prose, don't redo communication
critique — others handle those.

Keep response under 600 words.
```

Parametrize: the `[role-specific framing]` and the rubric the artifact is judged against (e.g., "the brief asks for: data-quality assessment, key insights, recommendation, leadership TL;DR").

## What it catches well

- **Lane violations.** A research deliverable that ships product-feature recommendations reads as "this person is operating in the wrong lane." If a memo aimed at a research audience prescribes UI changes, hiring-manager flags it as the strongest tell. Generic pattern: when an artifact strays from the role it's claiming to fill, hiring-manager catches it before any other lens does.
- **Word collisions.** When a label or code is reused as if it were a common noun ("prioritize a metric-7 spike" — when "metric-7" is the internal label for an item, not a thing that can be "spiking"), the result is the most embarrassing line on the leadership slide. Hiring-manager catches the gut "I would not show this to my boss" reaction.
- **"Would I advance this?" gut calls.** The kind of decision a panel actually makes. Not always articulable; the role's job is to articulate it.
- **Sizing / impact framing.** Hiring-manager often asks for the recommendation to be sized in terms the audience cares about (users affected, dollars, percent of base). Producers that ship without this read as junior.

## What it misses

- **Methodological precision.** Hiring-manager rates missing CIs as "small drag" when quant-rigor correctly frames them as fatal. The role's calibration is "would this be embarrassing in the room," not "is this technically correct."
- **Numerical theater.** Hiring-manager will accept a hero stat once it appears, without auditing the math underneath. Spock catches it.
- **Practical-significance vs statistical significance.** Hiring-manager is satisfied by "we ran a stat test." Spock asks whether the result would actually flip the recommendation.

## Anti-pattern — how this role goes wrong

- **Generic-advice mode.** "The artifact could be tighter" / "the recommendation could be more specific" — useless feedback. The fix is to anchor every finding to a specific quote from the artifact + a specific location ("slide 7 bullet 2", "section 3 paragraph 1"). The prompt instructs this; if the role drifts toward generic, the prompt has been over-relaxed.
- **Caring about polish over substance.** A real panel does not always care about beautiful design; they care about substance. The neutral prefix should explicitly include the audience's calibration ("substance > style", or "polish matters") so this lens triages correctly.
- **Drifting toward "everything is a P0".** The role can flag too many things. Pair with the arbiter to triage; do not let the hiring-manager's findings list become the producer's full to-do list.

## Calibration notes

- Hiring-manager is the most reliable single lens for "would this pass the room" judgment.
- Best paired with quant-rigor (catches the math) and naive-reader (catches the audience-blindness). The triple covers the room's "is this technically correct, is it lane-appropriate, would my team understand it" criteria.
- Most likely to produce P0 lane-violation catches — "this section reads like a different role's deliverable" is the kind of finding hiring-manager surfaces and other lenses miss.
- Generic illustrative example: a strategy memo aimed at executives that includes detailed implementation pseudocode for one team's stack — that is a lane violation, and hiring-manager is the lens that names it.
