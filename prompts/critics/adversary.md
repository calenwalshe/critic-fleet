# adversary

## Role

Auditor of prior critic rounds. Tests whether the critic apparatus itself is over-finding (manufacturing P1 nits) or under-finding (drifting sycophantic). The role's job is to look at what the prior rounds flagged and ask: "did they over-find? under-find? share a blind spot?"

## When to use

- Any round after the second iteration. The role assumes there's prior history to audit.
- Rounds where the producer is starting to push back on individual critic findings ("I think this one is wrong"). Adversary is the structural answer to "are the critics drifting?"
- NOT useful in round 1 (no prior history) or in single-round contexts.

## Prompt template

```
## YOUR LENS: ADVERSARY (auditor of prior eval rounds)

The artifact has been through [N] critic rounds. Internals tend to over-find;
externals can drift sycophantic OR over-find when given a "be harsh" prompt.
Your job is to audit whether THIS round is finding NEW substantive issues or
scraping noise.

Test for:
1. **An issue across all [N-1] prior rounds nobody fixed** — quote the artifact,
   say what's wrong.
2. **Externals over-found?** — what did the prior critic round flag that this
   round should reject?
3. **NEW issue neither camp caught** — through cold reading, what would a fresh
   reviewer notice?
4. **Shared blind spot** — what assumption have all critics been making
   unchallenged?
5. **Is this version over-engineered?** — has the producer been polishing prose
   rather than substantive analysis?
6. **Does the [core narrative arc] emerge from data or get IMPOSED by the
   producer's narrative?**
7. **Is this round itself reviewer-chasing?** — Are we polishing the same
   surface again?

Output:
1. **Prior critics over-found?** — what they flagged the artifact didn't
   actually need to fix.
2. **Externals under-found?** — what they missed.
3. **NEW issue neither camp caught** — specific, quote the artifact, explain.
   If none, say "no new issue surfaced; the prior rounds got everything."
4. **The blind spot all critics share** — defend with artifact evidence.
5. **Net adversarial verdict** — closer to ADVANCE-AS-IS or ANOTHER-ROUND.
   Don't split the difference.

Keep under 700 words. You audit reviewers; don't redo their job.
```

## What it catches well

- **Misleading-but-technically-correct framings.** When several critics are directly probing the same slide and all approve the headline, adversary's lens explicitly invites the "what would a fresh reviewer notice?" question that the others' lenses don't. It can catch framings that are technically true but rhetorically misleading — generic pattern: a hero label that filters to the most extreme response category and doesn't disclose the larger neighbouring category.
- **Reviewer-chasing detection.** When the producer is making edits that improve nothing except critic satisfaction, adversary calls it. Useful when the convergence-judge can't tell whether oscillation is real signal or noise.
- **Shared blind spots — partial.** Adversary sometimes catches what the briefed-critics share. But not always — adversary is itself briefed (see misses).

## What it misses

- **The naive-reader's defect class.** Adversary is briefed (it has the data dictionary, the version history, the prior critiques). It cannot un-brief itself. Defects of the form "code-name used as a grammatical subject" are invisible to adversary even when adversary is explicitly looking for "what would a fresh reviewer notice?"
- **The arbiter's job.** Adversary surfaces concerns; it does not produce a P0/P1 ranked fix list. The arbiter still has to triage.

## Anti-pattern

- **Drifting into "find something to disagree with."** When the prior rounds are actually right, adversary should say so plainly. The prompt's load-bearing instruction is "the right answer may be 'no new issue surfaced' — say so." If adversary is producing 5 new findings in a converged round, the prompt has been over-incentivized toward production.
- **Re-litigating closed conflicts.** Adversary should respect the arbiter's prior conflict resolutions. If a previous round's arbiter resolved a conflict in favor of one critic, this round's adversary should not re-open that fight.
- **Conflating "I would phrase it differently" with "this is wrong."** Adversary's bar should be "would a real reviewer flag this" not "could I have written this slightly better."

## Calibration notes

- Most valuable in mid-rounds (3–6) when the artifact is stable enough that there's prior history to audit but unstable enough that mistakes can still propagate.
- Best paired with convergence-judge. Adversary asks "are the critics finding things?"; convergence-judge asks "should we keep iterating?". The two together are the meta-layer that decides whether to ship.
- Adversary is structurally distinct from the other briefed critics — its lens explicitly looks at the apparatus rather than the artifact — but it shares their context-blindness. Pair with naive-reader for full coverage.
- Generic illustrative example: if every prior critic has been probing slide 1 and all approved the headline, adversary's job is to ask "what assumption is everyone making that lets this headline pass?" — sometimes the answer is the headline filters to one response category and the natural reading would include a neighbouring category.
