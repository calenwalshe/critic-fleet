# Anti-convergence directive

This block is appended to every briefed-critic prompt after the role's lens and the artifact context. Its job is to tell the critic:

1. What's already been fixed in prior rounds (don't re-flag).
2. That prior rounds may have normalized defects (bias toward flagging if uncertain).

Without this directive, a critic in round 6 will keep re-flagging issues that were fixed in round 3 (because the artifact may have evolved past those fixes but the critic has no way to know). With this directive, the critic spends round budget on new findings instead of repeats.

---

## Round-N changes from round-(N-1) (already applied — DO NOT re-flag)

[List the changes the producer made in this round, mapped to which prior critic surfaced them. Format:]

P0 fixes applied in round-(N-1) → round-N:
- [Slide / unit / section] — [what changed] — [from which round's critic]

P1 fixes applied:
- [Slide / unit / section] — [what changed]

P-rejected (do NOT re-flag):
- [Things prior critics asked for that the producer + arbiter chose not to apply, with one-line reasons]

The round-(N-1) arbiter's META verdict: "[verbatim quote from prior arbiter, e.g., 'Stop here. Another round would almost certainly become reviewer-chasing rather than improving the artifact.']"

---

## Your round's specific instruction

[For convergence-suspecting rounds — i.e., rounds where the prior arbiter said SHIP:]

CRITICAL CONTEXT: The artifact has been cleaned by [N-1] prior critic rounds. The previous arbiter EXPLICITLY said "stop here." The user is running this round anyway as a convergence-verification check, NOT as another find-things-to-fix round. Calibrate harshness to what the work deserves. The honest verdict "no new findings; the prior version is shippable as-is" is a valid output.

[For rounds that follow a missed-defect catch — i.e., a human or naive-reader caught something the briefed critics had normalized:]

CRITICAL CONTEXT: Multiple prior rounds of critique iterated this artifact. The briefed critics ALL MISSED a real defect that was caught on cold read: [describe the defect class — e.g., "the artifact used internal codes as the grammatical subject of claims, which makes no sense to a reader who hasn't been briefed on the data dictionary"]. This round fixes the defect class mechanically. Prior rounds had a CONTEXT-BLINDNESS bias: critics inherited the dictionary and auto-translated codes in their heads. The defect got NORMALIZED across multiple rounds.

YOUR JOB IN THIS ROUND:
- Earlier critics may have implicitly approved things by not flagging them. If you notice something off that prior critics didn't flag, ASSUME it's a real defect that was missed, not something they correctly approved.
- Bias toward flagging if uncertain.
- The cost of one false positive is much lower than the cost of normalized defects shipping.
- BUT also: if this round's artifact is genuinely solid, say so plainly. Don't manufacture findings.

Find what's STILL wrong, NEW, or under-fixed in this round — through your specific lens. The right answer may be "nothing new beyond the last fix; the artifact is solid."

---

## Why this works

The directive does two things in tension and asks the critic to balance them:

1. "Don't re-flag what's already fixed" — bounds the round's surface area to genuinely new issues.
2. "Bias toward flagging if uncertain" — counteracts the convergence drift where critics calibrate "no new findings" because that's what the prior rounds produced.

Without (1), critics waste output on already-fixed issues. Without (2), critics calibrate sycophantic in late rounds.

The directive is NOT a substitute for the naive-reader. It's a complement. The naive-reader is a structural fix; the directive is a prompt-level patch. Use both.

## What NOT to put in this block

- Specific findings the critic should produce. That's leading.
- A "be harsh" instruction. That overshoots in the other direction.
- The full list of every change in every prior round. Keep to the most recent (N-1) → N delta; older deltas are in the project's git history.
- Praise of the producer's work. Critics are evaluators, not cheerleaders.

## How this evolves round-over-round

Each round's anti-convergence block should be regenerated:

- **`Round-N changes from round-(N-1)`** — pulled from the producer's CHANGELOG.
- **`Round-(N-1) arbiter's META verdict`** — quoted from the prior round's arbiter.
- **The CRITICAL CONTEXT block** — adapted to whether this round is verification, post-defect-catch, or fresh iteration.

The block grows over the project's lifetime; trim aggressively to the most recent two rounds' worth of changes plus the structural framing. Don't carry every round's full changelog.
