# convergence-judge

## Role

Meta-lens. Asks one question: "Is the artifact genuinely converged, or are we still in real-improvement territory?" Verdict is binary: SHIP / SHIP-WITH-MINOR-EDITS / SHIP-WITH-MAJOR-EDITS / ROLLBACK-TO-PRIOR.

## When to use

- Any round after the second iteration. Cannot operate on round 1 (no convergence history to assess).
- Rounds where the producer is suspecting "we might be done." Convergence-judge is the structural answer.
- NOT useful as a sole lens — its job is meta, not first-pass critique.

## Prompt template

```
## YOUR LENS: CONVERGENCE JUDGE

[N] critic rounds have shipped fixes. Your single job: is the artifact
genuinely converged, or are we still in real-improvement territory?

Specifically answer:
1. **Has improvement been monotonic, or are we adding noise?** [Cite specific
   real fixes from earlier rounds.] Is the most recent round still in
   real-improvement territory or polish-of-polish?

2. **Edit budget consumed.** [Cite per-round word deltas.] The artifact is at
   ~X words across Y units — is it AT or PAST optimal tightness?

3. **Iteration noise vs improvement test.** If we ran another two rounds with
   the same critic apparatus, would each version be detectably better, or
   oscillate around the current version?

4. **Should we ship the current version, or roll back?** If you'd roll back,
   which unit(s) lost something in iteration?

5. **What's the strongest case for the current version vs the prior?** Make it
   honestly. If you can't make it, say so.

6. **What's the strongest case AGAINST the current version (i.e., for shipping
   the prior unchanged)?** Make it honestly.

End with a 1-line verdict: SHIP / SHIP-WITH-MINOR-EDITS /
SHIP-WITH-MAJOR-EDITS / ROLLBACK-TO-PRIOR.

Keep under 800 words. You are explicitly authorized to say "this version =
prior version, no edits needed" if that's what the evidence supports.
```

## What it catches well

- **Oscillation as a convergence signal.** Generic pattern: when the same critic apparatus would produce nearly the same output on the next two rounds, the remaining tensions are inherent tradeoffs, not unresolved defects. Convergence-judge's job is to call this and stop the iteration.
- **Edit-budget exhaustion.** When the per-round word delta drops below ±3% and the prose-density critic is producing the smallest output of any role, the artifact is genuinely at its tight-edge. Convergence-judge calls this.
- **Inherent-tradeoff territory.** Some tensions are real but unresolvable: leadership clarity vs technical precision, decisive recommendation vs caveat discipline. Different critics will oscillate on these forever. Convergence-judge identifies them as inherent and stops the iteration.
- **Cross-slide arithmetic consistency.** Convergence-judge's prompt invites cross-unit checks ("does the artifact's spine survive an end-to-end read?"). Sometimes this catches load-bearing math errors that other roles miss because each is anchored to a single slide.

## What it misses

- **The cold-read defect class.** Convergence-judge IS briefed; it inherits the same context-blindness as the other expert critics. Defects that depend on the audience not having the briefing are invisible to it.
- **First-pass findings.** Convergence-judge cannot evaluate round 1 — there's no history. Its value is purely meta.
- **Whether the convergence is real or apparent.** When critics have learned the producer's private language, they will all agree the artifact is converged. Convergence-judge agrees with them. The naive-reader is the structural fix.

## Anti-pattern

- **Treating SHIP as a tie-breaker.** Convergence-judge's verdict is advisory, not binding. The producer / human in the loop has the final call. A SHIP verdict from convergence-judge does not override a HIGH flag from the naive-reader.
- **Letting convergence-judge re-litigate findings.** The role's job is meta. If it starts producing finding-level critiques (e.g., "section 5 should say X, not Y"), the prompt has drifted. Re-anchor on the meta question.
- **Demanding a verdict when the evidence is split.** "SPLIT-THE-DIFFERENCE" is not a valid output. Convergence-judge should commit. If the evidence genuinely doesn't support a verdict, the role should pick the more-conservative option (RUN-ANOTHER-ROUND > SHIP).

## Calibration notes

- Best added in the round where the producer first suspects "we might be done." The role's verdict at that point is the cleanest signal of whether to continue.
- Output stability is the signal — convergence-judge's findings should not oscillate even when the artifact is oscillating, because the meta question has cleaner anchors than the finding-level questions.
- Best paired with naive-reader. Convergence-judge says "the critics agree we're done"; naive-reader says "the audience can't read this." Both lenses together are the structural fix to the false-convergence trap.
- Generic illustrative example: when round 6 says SHIP and round 7 produces zero new findings, convergence-judge's "the next round will look like this round" verdict is correct — the briefed-critic axis is genuinely converged. The naive-reader is the lens that can override it.
