# PLAYBOOK — running a critic round on a new artifact

This is the operational HOW. For the WHY, see `methodology.md`.

The pipeline assumes:

- The artifact is a single text file (or a directory you can concatenate into one). Decks export to text; papers are markdown; memos are markdown; PRDs are markdown.
- You have an `ANTHROPIC_API_KEY` set.
- You've installed this repo (`pip install -e .` from the repo root).

A round produces:

- N `critique-<role>.md` outputs (one per critic, in `findings.json`).
- 1 arbiter synthesis with a P0/P1/P2 fix list (in `findings.json`).
- A round-level summary (write by hand or have a producer agent generate one).

---

## Step 1 — stash the artifact

Put the artifact in a project folder. By convention:

```
your-project/
├── round-1/
│   ├── artifact.md
│   ├── findings.json     # produced by the orchestrator
│   ├── CHANGELOG.md      # what the producer changed for this version
│   └── SUMMARY.md        # round-level wall-clock + what was applied
├── round-2/, round-3/, ...
└── docs/                 # original brief, rubric, supporting data (for briefed critics)
```

The critic round writes its outputs **adjacent to the version being critiqued**, so round-(N+1) producer can see round-N's findings without hunting.

If it fails: just a path issue. No dependencies.

---

## Step 2 — build a round-1 deliverable (producer)

Either by hand or by a producer agent. The producer's job is to ship something coherent enough that the critics have a target to react to. A round-1 doesn't have to be good. The first round's job is to find what's load-bearing wrong, not what's polish.

A round-1 with bugs in the math is expected; that's what round-2 is for. Don't run critics on a half-rendered artifact.

---

## Step 3 — pick the rotation

Pick which roles are appropriate for the artifact:

| Artifact type | Recommended roles |
|---|---|
| Hiring/exec deck | hiring-manager, quant-rigor, communication, prose-density, spock, naive-reader, convergence-judge |
| Research write-up / paper | quant-rigor, spock, adversary, naive-reader, convergence-judge, communication |
| Product PRD / strategy doc | hiring-manager (as exec), communication, adversary, naive-reader, prose-density |
| Code review / RFC | quant-rigor (renamed "code-rigor"), adversary, prose-density, naive-reader |

The minimum viable rotation is **5 lenses** (hiring-manager, quant-rigor, communication, naive-reader, convergence-judge) — these cover the four orthogonal axes (will-it-pass, is-it-right, is-it-clear, will-a-cold-reader-get-it) plus the meta question (have we converged).

The full-fat rotation is **8 lenses** (the above + prose-density, spock, adversary). You can rotate which 7 to run if cost is tight, but the naive-reader is non-negotiable — every round should include it.

---

## Step 4 — run the parallel pass

```bash
python -m critic_fleet.orchestrator \
    --artifact your-project/round-1/artifact.md \
    --critics hiring-manager quant-rigor communication naive-reader convergence-judge \
    --out your-project/round-1/findings.json
```

The orchestrator fans out N critic calls concurrently via `asyncio.gather` against the Claude API. Each critic gets:

- Its system prompt: `prompts/neutral.md` + `prompts/critics/<role>.md` (or `prompts/stripped-context.md` for the naive-reader).
- Its user message: the artifact text, with `cache_control: ephemeral` so the N critics share one prompt-cache hit.

Wall-clock: 30–90 seconds depending on critic count and artifact size. The artifact is the largest repeated input; cache reuse means the per-critic marginal cost is just the role prompt + the output, not another full re-read.

---

## Step 5 — consolidate via the arbiter

The orchestrator runs the arbiter automatically after the critics return. The arbiter prompt:

1. Lists each critic's verbatim output.
2. Asks for: (a) cross-critic agreements, (b) conflicts and how to resolve, (c) a P0/P1/P2 ranked fix list, (d) a one-line ship verdict.

The arbiter is **structurally distinct from the critics.** Its job is conflict resolution and triage, not finding new things. If it surfaces a new finding the N critics missed, that's a signal something is structurally off (likely a missing lens — typically the naive-reader).

If you want a more capable model for the arbiter than for the critics, swap the model argument in `arbiter.run_arbiter`. The reference uses the same model for both.

---

## Step 6 — producer for round-(N+1)

The producer reads the arbiter's fix list and applies it. By convention the producer writes:

- `round-(N+1)/CHANGELOG.md` — what changed and why, mapped to which critic / arbiter directive.
- `round-(N+1)/artifact.md` — the new version.
- (optional) `round-(N+1)/SUMMARY.md` — round-level wall-clock data, what was applied vs rejected.

The producer is allowed to reject arbiter fixes if the producer can articulate a defensible reason. Common rejection patterns:

- "This would chase a single critic's preference" (when the arbiter sided with one against four).
- "This would re-introduce a defect we fixed in round-(N-1)" (when the arbiter forgot the local history).
- "This is a P2 nit and the round is converging" (when the marginal value is low).

For each rejection, the producer writes one line in CHANGELOG. That trail lets the convergence-judge see whether the producer is genuinely converging or stonewalling.

---

## Step 7 — repeat until convergence-judge says SHIP

The convergence-judge is a critic role like the others, but its verdict is binary: SHIP or RUN-ANOTHER-ROUND. It compares:

- Has improvement been monotonic, or are we adding noise?
- Edit budget consumed (word-count delta per round; >+5% is bloat).
- Iteration noise vs improvement (would round-(N+1) and round-(N+2) be detectably better, or oscillate?).
- The strongest case for and against shipping the current version.

When convergence-judge says SHIP and the other briefed critics agree, you're converged on the briefed-critic axis. **Don't ship yet.** Run one more round with the naive-reader (next step).

---

## Step 8 — anti-convergence check (naive reader at minimum) before shipping

Even after convergence-judge says SHIP, run one more round with at least the naive-reader lens. The naive-reader prompt is in `prompts/stripped-context.md`. It is the cheapest insurance against the cold-read defect class.

The naive reader is **structurally different from every other lens.** It does not get the data dictionary, the analysis code, or the version history. It reads cold. The cost is ~1 lane / ~60s of wall-clock. The benefit is catching the defect class no briefed critic can catch by design.

If the naive reader surfaces nothing (or only known low-priority friction), ship. If it surfaces anything tagged HIGH, treat as P0 — the briefed critics couldn't see it, so by definition no other lens will catch it on a re-round.

If the naive reader's 30-second-exec-read summary doesn't land coherently, the artifact has a structural problem (the strategic story isn't reaching a cold reader at all). That's worth fixing before any other polish.

---

## Step 9 — ship

The deliverable is whatever the artifact is — a deck PDF, a research paper, a memo. The pipeline produces both the artifact and the audit trail (the arbiter's fix list per round + the CHANGELOGs + the round summaries + the final naive-read summary). Both are valuable: the audit trail is itself a signal of how the producer thinks.

---

## Common failure recovery

| Symptom | Likely cause | Fix |
|---|---|---|
| One critic's output is empty | API error in that single call | Re-run that critic specifically; the orchestrator surfaces errors per-critic in `findings.json`. |
| Arbiter output is "concatenation, not arbitration" | Critic outputs too long; arbiter overwhelmed | Truncate critic outputs to top 5 findings each before the arbiter pass. |
| Convergence-judge says SHIP, naive-reader flags HIGH | False convergence on the briefed axis | Don't ship; apply naive-reader's HIGH fixes, run one more round including naive-reader. |
| Critics flagging the same things round after round | Anti-convergence directive missing or wrong | Update `prompts/anti-convergence.md` with the most recent fixes; the directive should evolve every round. |
| Critics never disagree | Critic prompts too similar; lenses overlapping | Re-read `prompts/critics/README.md`; pick non-overlapping lenses, especially make sure naive-reader is in. |

The pipeline is a reference implementation. Fork the orchestrator for retry logic, rate-limit handling, multi-vendor support, or anything else your run needs.
