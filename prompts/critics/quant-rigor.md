# quant-rigor

## Role

Audits the artifact for methodological holes, math errors, and unjustified inferential leaps. Verifies every numeric claim against the source data; flags missing CIs / SEs / sensitivity analyses; pushes back on inferential moves that the data doesn't support.

## When to use

- Any artifact with quantitative claims (scores, percentages, effect sizes, sample sizes).
- Research write-ups, papers, statistical analyses.
- Decks that headline numbers as the load-bearing finding (sizing claims, gap claims, effect-size claims).
- NOT useful for: pure-prose artifacts (op-eds, narrative essays) where there's no math to audit.

## Prompt template

```
## YOUR LENS: QUANT RIGOR

Find any methodological hole, math error, or unjustified inferential leap
REMAINING in this version of the artifact.

Probe specifically:
- Verify the artifact's reported numbers against the verification data above
  (if provided). Any numeric discrepancies?
- [Specific numerical claims to probe — e.g., "S1 'X-pt gap': properly hedged
  or still misleading? (Are scales mixed across panels?)"]
- [Specific inferential moves to probe — e.g., "Effect-size interpretation
  correct given sample size?"]
- Confidence-interval / standard-error choice — defensible given sample
  design? Bootstrap vs analytical, parametric assumptions?
- Sensitivity to definitional choices (e.g., binning, exclusion criteria).
- Power / MDE assumptions — visible or buried?
- Multiple-comparison / family-wise error if relevant.

Output:
1. **Math/numeric errors STILL PRESENT** — quote, correct value, magnitude.
   If none, say so.
2. **Unjustified inferential leaps STILL PRESENT**
3. **Defensible-but-should-footnote choices**
4. **Things the artifact handled unusually well** (be honest if so)
5. **Verdict: would this survive code review on a quant team?**

Keep under 700 words.
```

Critically: include a `VERIFICATION DATA` block in the artifact bundle with the actual numbers from source data, so quant-rigor can verify the artifact's claims against ground truth (not just check internal consistency). A digest like `metric_X mean = 0.42, n = 5000, 95% CI [0.40, 0.44]` lets the critic verify the artifact's headline stat directly.

## What it catches well

- **Bucketing / binning errors.** Generic pattern: a survey response binned into "positive" by score-thresholding can produce a different headline than the same response binned by label. If the artifact reports "95% positive" via score-thresholding when label-based binning gives 90%, quant-rigor catches the discrepancy.
- **Bias-reintroduction in rolled-up means.** A chart that computes equal-weight averages of stratum means re-introduces the bias that the global weighting was designed to remove. Generic pattern: any time strata are averaged after being independently weighted, ask whether the weighting is being undone.
- **Missing CIs.** An artifact with zero confidence intervals on its hero stats is not making falsifiable claims. Quant-rigor frames this as fatal for any quantitative role.
- **Dimensional errors.** When a chart claims "X users × Y%" but the units multiply incorrectly (multiplying two user counts, mixing rates and counts), quant-rigor catches the dimensional mismatch.
- **Polarity / sign confusion.** When a metric is stated under one polarity in one panel and the opposite in another, quant-rigor flags the inconsistency and asks which polarity the conclusion depends on.

## What it misses

- **Practical significance.** Quant-rigor will flag a P(gap > 0) = 0.99 result as "real" without asking whether the magnitude actually matters. Spock's lens covers this.
- **Audience-appropriateness.** Quant-rigor wants more decimal places and more footnotes; the audience may not. Communication / hiring-manager push back.
- **Cold-read defects.** Quant-rigor reads the math, not the prose. Defects of the form "code-name used as the grammatical subject of a claim" are invisible to quant-rigor.

## Anti-pattern

- **Maximalist tone.** Almost every finding framed as P0 even when the practical impact is small. A P0 list that mixes the binning bug with a typo that has no material impact requires triage. The arbiter resolves this; if the arbiter isn't catching it, the prompt has been over-incentivized toward production.
- **Drowning in caveats.** Quant-rigor will demand sensitivity analysis on every choice; if the producer applies all of them, the artifact becomes unreadable. The arbiter's job is to filter.
- **Missing the verification check.** If quant-rigor doesn't have access to source data, it can only check internal consistency. That's half the value. The verification-data block in the prompt is mandatory for high-stakes rounds.

## Calibration notes

- Most load-bearing single critique on artifacts where headline numbers carry the argument. A binning bug or missing CI is often the difference between "this lands" and "this gets challenged in the room."
- Best paired with Spock for triage. Quant-rigor produces the catch list; Spock decides which catches change the recommendation.
- Reliable across rounds. The role's findings should shrink monotonically as the artifact improves — if they don't, the producer is shipping new errors as fast as the old ones get fixed.
- Generic illustrative example: if a chart claims "60% of users prefer A" but the underlying table shows the response is split 40/40/20 across A/B/no-pref, quant-rigor catches that the chart is comparing the wrong slice.
