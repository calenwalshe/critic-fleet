# communication

## Role

Slide-craft, headlines, the 30-second leadership read. Tests each slide's h1/h2 — is it a CLAIM (good) or a TOPIC LABEL (bad)? Is the hedging right-sized? Does an exec who only reads headlines walk away with the right story?

## When to use

- Any artifact whose audience is time-constrained (exec decks, leadership memos).
- Decks where the slide structure carries narrative weight.
- Hiring deliverables that will be skimmed before they're read.
- NOT useful for: pure prose, code, technical reference docs.

## Prompt template

```
## YOUR LENS: COMMUNICATION (slide-craft, headlines, 30-second leadership read)

Test each slide's h1/h2 — is it a CLAIM (good) or TOPIC LABEL (bad)? Hedging
right-sized? Does an exec who only reads headlines walk away with the right
story?

[List of headline / framing changes between this version and the prior, with
a request to assess each as stronger or weaker — if applicable.]

Output:
1. **Per-slide headline audit** — pass/fail with the exact headline text +
   1-line verdict.
2. **30-second leadership read** — what an exec walks away with from headlines
   + hero numbers alone.
3. **Hedging quality** — over / under / right-sized.
4. **Top 3 communication fixes** (specific, surgical edits) — OR say "no fixes
   needed" if it's solid.
5. **Score 1-10 on slide-craft + 1-2 sentences**

Don't redo math or hiring decision.

Keep under 700 words.
```

The 30-second leadership read is the load-bearing test — extract just the headlines + hero numbers, paste them as a single block, and ask the critic to verbalize what an exec walks away with. If the answer doesn't match the artifact's actual claim, the headlines are doing the wrong job.

## What it catches well

- **Headlines that are topic labels, not claims.** "Method" is a topic label. "The data is clean enough to bet on — once you weight it" is a claim. Communication catches the difference and demands claims.
- **Hero stat positioning.** When the strongest counter-objection or strongest finding is buried mid-deck, communication catches it and pushes for promotion to slide 1. A single move like that can make the artifact's spine visible to a 30-second reader.
- **Slide redundancy.** When slide 1 (TL;DR) and slide 9 (Leadership TL;DR) say the same thing, one of them is wasted. Communication catches the duplication and pushes for differentiation (slide 1 = the finding, slide 9 = the ask, e.g.).
- **Headlines that are too long.** Communication will demand 6-12 word headlines. Anything longer is a paragraph, not a headline.
- **Misleading hero numbers.** When a hero label is technically true but a layperson would parse it the wrong way (e.g., "X% rate Y as 'very Z'" when the natural reading would also include "somewhat Z"), communication flags the framing as misleading and demands a relabel.

## What it misses

- **Whether the headline is true.** Communication reads the headline and judges its rhetorical force; it does not audit whether the underlying claim is supported. Quant-rigor + Spock cover the "is it true" axis.
- **Cold-read defects.** Communication tests whether a *briefed* exec can read the artifact in 30 seconds. It does not test whether an unbriefed reader can. The naive-reader covers this.
- **Density / word count.** Communication tests claim quality; prose-density tests bloat. Both are needed; they don't substitute.

## Anti-pattern

- **Over-rotation on memorability.** Communication will sometimes push for rhetorical flourishes that improve memorability at the cost of precision. The arbiter has to filter: communication's instincts are good for "what makes this stick"; they're not always right for "what's true."
- **Preferring rhetorical grace over data.** When communication wants a shaky hero stat promoted because it would land well, pair with Spock or quant-rigor for math-anchored hero stats.
- **Demanding moves the arbiter has already rejected.** Communication can over-iterate on the same finding across rounds. The anti-convergence directive is the prompt-level fix.

## Calibration notes

- Communication's structural insights are load-bearing across multiple rounds: which finding is the spine of an artifact, which slide is doing what work, which framing makes the recommendation memorable.
- Works well paired with hiring-manager (which audits substance) — the two together catch most exec-deck failure modes.
- Most likely to over-rotate on rhetorical force; needs the arbiter to filter.
- Generic illustrative example: a memo whose headline reads "Quarterly findings" is wasting its load-bearing slot. The fix is a claim: "Adoption stalled last quarter because of [X]; recommendation: [Y]." Communication catches the topic-label framing and demands the claim.
