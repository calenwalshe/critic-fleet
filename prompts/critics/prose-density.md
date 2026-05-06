# prose-density

## Role

Word counts, sentence length, scannability. Catches bloat, sentences > 25 words, redundant caveats, paragraphs that say the same thing twice.

## When to use

- Decks where slide density risks pushing the audience past their attention budget.
- Submissions where the audience has explicitly said "substance > style" — i.e., dense is OK if it's load-bearing, but bloat is a tell.
- Research write-ups where the abstract / TL;DR has bloated to four paragraphs.
- NOT useful before content is content-validated. Run prose-density LATE, after quant-rigor + hiring-manager have certified what's load-bearing. Otherwise prose-density will trim text the team will later need to restore.

## Prompt template

```
## YOUR LENS: PROSE DENSITY (word counts, sentence length, scannability)

[Note any net-word delta between this version and the prior so the role can
assess whether the artifact is now appropriately dense, over-dense, or could
lose more.]

Output:
1. **Per-unit word count + verdict** — over / right / under.
2. **Sentences > 25 words** — quote each + tighten suggestion.
3. **Phrases that could be cut without losing meaning** — list with location.
   If none, say so.
4. **Units that pass vs fail the 30-second test**.
5. **Net assessment** — over-dense / right-sized / could lose another 10–20% /
   under-dense.

Don't audit math, hiring, or communication craft.

Keep under 600 words.
```

## What it catches well

- **Paragraph 2 is paragraph 1 reworded.** When the same finding is restated from a slightly different angle without adding information, prose-density catches the duplication and the producer can cut the second paragraph without losing anything.
- **Caveats that earn their words vs caveats that don't.** Prose-density will identify which hedging is load-bearing and which is throat-clearing.
- **Paragraphs that should be bullets.** Reading time / scannability tradeoff.
- **Bullets > 4 in a list.** Audience attrition. Trim or split.
- **Word-budget triage on text the team has already content-validated.** Prose-density's most reliable use case.

## What it misses

- **Whether what's being shortened is correct.** If prose-density tightens a passage that contains a load-bearing error, the error gets locked in as "tightened canonical wording." Always run prose-density AFTER content has been audited, not before.
- **Numerical theater hidden in long paragraphs.** Prose-density may approve a 40-word paragraph as "load-bearing" without auditing whether the load it bears is real.
- **Slide-level structural problems.** Prose-density operates at the sentence/paragraph level. Communication operates at the slide level. Both are needed.

## Anti-pattern

- **Trim-everything mode.** A density critic that treats all words as equally cuttable will produce a tighter but less true artifact. The prompt should explicitly distinguish "phrases that could be cut WITHOUT LOSING MEANING" from "phrases that could be tightened" — they are different asks.
- **Promoting a stat to hero treatment because the layout has space.** Prose-density should not make layout decisions that have content implications. Layout suggestions belong to communication.
- **Running before content is validated.** Will lock in errors as "tightened canonical wording." Always after.

## Calibration notes

- Achievable word reduction without losing load-bearing claims is real and worth chasing. A 30%+ reduction across 2-3 rounds without losing meaning is a healthy signal.
- The role's instinct to cut "what we hold back" content is often right; the artifact gets tighter and more actionable.
- Best run AFTER quant-rigor + Spock have certified the underlying claims, never before.
- The role's findings tend to shrink fastest as the artifact converges; in late rounds prose-density should be producing the smallest output of any critic role.
- Generic illustrative example: a paragraph that opens "It is worth noting that, broadly speaking, ..." is throat-clearing — prose-density catches and cuts the first 8 words.
