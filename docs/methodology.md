# METHODOLOGY — why each design choice

This is the WHY. For the HOW, see `playbook.md`.

The pipeline is a stack of structural choices, each made because the simpler version of the choice has a known failure mode. The choices, in order:

1. Parallel critic roles instead of a single critic-loop.
2. Multiple model families instead of a single model (when budget allows).
3. A naive-reader lens with stripped context, structurally distinct from briefed critics.
4. An explicit arbiter instead of an implicit pick-the-loudest-finding heuristic.
5. The human in the loop as a calibration anchor.

---

## 1. Why parallel critics instead of a score-loop

The naive starting design is: one critic, one rubric, score 1–10, iterate until the score tops out. This is what most people reach for first. It fails for three reasons:

- A single critic produces a *style* of feedback, not a coverage of the artifact. A hiring-manager-shaped critic catches lane violations but underweights statistical rigor. A quant-rigor critic flags every CI-related sin as P0 even when the practical impact is zero. Neither alone produces a balanced fix list.
- A score-loop optimizes the score. Models are good at gaming a single number — they will find phrasings that the critic likes without changing what the artifact says.
- A score-loop has no principled stop condition. "Stop when the score is 9/10" means stopping when the producer learned which words this critic likes.

Parallel critics with non-overlapping rubrics force coverage. The hiring-manager finds embarrassments; quant-rigor finds bugs; communication finds slide-craft failures; prose-density finds bloat; spock finds practical-significance theater. The arbiter resolves conflicts between them.

A round will surface multiple cross-critic conflicts, each of which maps to a real artifact-level decision the producer would otherwise make implicitly. Single-critic loops surface zero conflicts, because there's nothing to conflict with — and the artifact decisions get made implicitly inside the producer's prompt.

---

## 2. Why multiple model families > single model

Different model families have different reading-comprehension patterns: where they get stuck, what they auto-translate, what register of feedback they gravitate toward. Running all of them in parallel surfaces the union; running one and asking it to "be diverse" surfaces the intersection.

Specifically:

- One model family will catch numerical-theater issues another approves.
- A different family will produce the most aggressive lane-appropriateness lens.
- A third will catch mechanical errors (binning bugs, label mislabels) that the others miss because their default attention is elsewhere.

The cost of multi-model is prompt engineering: each family has model-specific quirks (some over-hedge, some under-quote the artifact, some auto-translate jargon). Each requires a slightly different shared prefix. The benefit is genuine reasoning diversity that within-family fan-out does NOT give you.

The reference orchestrator in this repo targets a single vendor (Anthropic) for simplicity. Adapting to multiple vendors is a 30-line change to `call_critic`. If you're running high-stakes rounds, do it.

---

## 3. Why naive-reader is structurally distinct from briefed critics

Briefed critics auto-translate. When their prompt includes the data dictionary, they read every code in the artifact through the dictionary in their head. A sentence like "metric-X is excited about the new release" reads as "the [thing metric-X measures] is excited about the new release" — which is the same nonsense, just with the nonsense hidden.

This is not a calibration error. It is a structural property of briefed reading. You cannot tell the briefed critics "be naive" — that would defeat what they do (they need the briefing to audit the math, the methodology, the rubric).

The fix is to add a separately-prompted lens whose context is intentionally stripped. The naive-reader prompt:

- Has no data dictionary or schema.
- Has no analysis code.
- Has no verification data.
- Has no original brief or rubric.
- Has no version history.

The naive reader has only the artifact text. It reads cold. It catches:

- Jargon used as the grammatical subject of claims.
- Code names introduced before they are defined.
- Internal version references in customer-facing prose.
- Analyst scratchpad leaks.
- Forward references that break the cold read.

The naive reader's misses are also structural: it can't catch arithmetic errors (no source data), can't catch methodology defects (no analysis context), can't catch lane violations (no role expectations). It is a complement, not a replacement.

The two lens classes are **complementary, not redundant.** Briefed critics simulate co-authors. The naive reader simulates the actual audience. The producer's audience is the 30-second exec read, not the briefed reviewer.

The general principle: **for any artifact whose audience is structurally different from the producer's collaborators, you need a lens that simulates that audience.**

---

## 4. Why an explicit arbiter is necessary

Without an arbiter, N parallel critic outputs are an unranked pile. Three things go wrong:

- **Conflicts are silent.** Communication wants the hero stat promoted; Spock wants it killed. Without an arbiter, the producer either picks one (and hopes) or averages them — and averaged feedback often produces a strictly worse artifact than either pure direction.
- **P0 / P1 / P2 ranking is implicit.** Every critic's findings tend to read as P0 in their own voice. The arbiter is the only step that says "this is the one defect that matters; these three are P1; this list is P2 nits."
- **Convergence judgment is unanchored.** "Are we done?" is a meta-question that no individual critic can answer (each has its own "done" criterion). The arbiter explicitly answers it with a one-line ship verdict.

The arbiter is also the place where **convergence pressure first appears.** Once the arbiter has said "we're solid; another round would be reviewer-chasing," every subsequent critic prompt that includes that context will calibrate toward "no findings." That's why the anti-convergence directive ends with "earlier critics may have implicitly approved things by not flagging them — bias toward flagging if uncertain" — to fight the convergence calibration. The naive reader is the structural fix; the prompt-level "bias toward flagging" is the temporary patch.

---

## 5. The human in the loop

LLM critics are reliable on the axes they audit. They are blind to defects whose audience is structurally different from the producer's collaborators. The cold-read defect class is the canonical example: briefed reviewers (LLM or human) auto-translate, and a defect that depends on the audience not auto-translating will survive any number of briefed-reviewer rounds.

The detection mechanism for this class is **reading the artifact through the eyes of the actual audience.** The naive-reader lens automates this; the human verifies it.

The human's role is:

1. **Audience proxy.** Read the artifact at least once with no internal monologue about what the team meant. The naive reader automates this; the human verifies it.
2. **Prompt calibration.** Adjust the shared prefix between rounds when the critics are over- or under-finding. "Bias toward flagging if uncertain" is a calibration knob the human turns when the prior round's arbiter said SHIP and the producer suspects false convergence.
3. **Ship decision.** The arbiter's one-line verdict is advisory. The human ships. The arbiter has been wrong; specifically, an arbiter that says SHIP based on briefed-critic agreement can be overridden by a HIGH flag from the naive-reader.

The pipeline is not autonomous. The human-in-the-loop is the only step that can decide whether the artifact's audience has actually been served.

---

## What this is not

A few things this methodology explicitly does NOT claim:

- It does not replace expert review. A real domain expert in the audience seat would catch cold-read defects on first read; the pipeline is a *bridge to* expert review, not a replacement.
- It does not work on artifacts where the audience IS the producer's collaborator. If you're writing for the same team that's reviewing, every critic IS the audience, and the naive-reader lens is gratuitous.
- It does not scale to artifacts whose verification requires the artifact's full context. Code reviews on a tightly-coupled module: the naive reader can't read code without the codebase. The structural fix there is a different stripped-context approach (e.g., reading only the public interface).
- It does not produce better artifacts than a careful single producer. It produces artifacts that have been *audited from more angles*. That's a different and lesser claim.

The genuine value of the pipeline is making the audit explicit, parallelizable, and versionable. The producer's decisions become legible (every fix is traceable to which critic flagged it), the convergence becomes anchored (the arbiter's ship verdict is the gate), and the cold-read defect class becomes catchable (the naive reader is the structural fix).
