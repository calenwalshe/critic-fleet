# arbiter

## Role

Conflict resolution and triage across the N parallel critics. Reads all critic outputs, identifies cross-critic agreements (high-confidence P0s) and conflicts (where two roles want opposite actions), produces a P0/P1/P2 ranked fix list, ends with a one-line ship verdict.

The arbiter is **structurally distinct from the critics.** Its job is not to find new things — that's the critics' job. Its job is to filter, rank, and resolve.

NOTE: this file documents the arbiter as a role. The actual prompt the orchestrator uses lives at `prompts/arbiter.md` (one level up). This file is the human-readable companion.

## When to use

- Every round. The arbiter is the load-bearing synthesis step.
- Always after all critics have written outputs. The arbiter's input is the concatenated critic outputs.
- NOT useful as a sole lens (it has nothing to arbitrate without prior critics).

## What it catches well

- **Cross-critic agreement → high-confidence P0.** When 4 of 6 critics flag some flavor of "slide N is broken" (numerical theater, dimensional error, sizing overreach), the arbiter promotes it to the round's top P0.
- **Resolving rhetorical-vs-statistical tensions.** When communication wants a hero stat promoted and Spock wants it killed because the math underneath is theater, the arbiter sides with whichever critic has the stronger evidence (usually Spock, when the numbers don't survive sensitivity).
- **Triaging a maximalist quant-rigor list.** When quant-rigor flags 10 P0s, 5 fatal and 5 typos, the arbiter triages: top 5 to producer, bottom 5 noted but deferred.
- **Calibrating ship verdicts.** The arbiter's one-line SHIP / SHIP-WITH-EDITS / RUN-ANOTHER-ROUND verdict is the cleanest signal the producer gets each round.

## What it misses

- **Things the critics didn't surface.** The arbiter cannot find what no critic flagged. If every briefed critic shares a blind spot, the arbiter inherits it.
- **The cold-read defect class.** Same reason. The arbiter inherits the briefed-critic context-blindness because its input is the briefed critics' output. The structural fix is to ensure naive-reader is in the rotation; then the arbiter sees naive-reader's flags and can promote them.

## Anti-pattern

- **Producing a list that's strictly the union of critic findings.** That's not arbitration; that's concatenation. The arbiter must prune.
- **Splitting the difference on every conflict.** "We could go either way; let's add a footnote" is sometimes correct, often a cop-out. Arbiter should commit when the evidence supports it.
- **Ignoring the convergence-judge's verdict.** When convergence-judge says SHIP and the other critics agree, the arbiter should not manufacture a fix list to keep iterating. Honest "SHIP; no edits required" is a valid output.
- **Letting the prompt grow.** As the arbiter's input scales O(N critics), it's tempting to include the full critic outputs. For >5 critics, truncate to top 5 findings each. Very large arbiter prompts hit length limits and the model's reasoning quality drops.

## Calibration notes

- Across rounds, the arbiter should produce the cleanest single output to feed the producer. Format: numbered conflicts, P0/P1/P2 list, ship verdict.
- When an arbiter SHIP verdict is followed by a zero-new-findings next round, that confirms the arbiter was right on the briefed-critic axis. But arbiter is reliable only on the briefed-critic axis; pair with naive-reader for full coverage.
- Best run last. The arbiter needs all critic outputs in hand. Don't try to run arbiter and any critic in parallel.

## Model selection

The arbiter benefits from a more capable model than the critics:
- The prompt is large (N critic outputs concatenated).
- The reasoning is intricate (cross-find conflicts, severity calibration).
- The output benefits from longer thinking depth.

In the reference orchestrator the arbiter uses the same model as the critics (default `claude-sonnet-4-5`). For higher-stakes runs, swap the arbiter to a larger model — change the `model=` argument in `run_arbiter`.
