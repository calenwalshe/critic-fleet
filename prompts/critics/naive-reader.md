# naive-reader

## Role

The load-bearing lens. The only critic whose prompt strips the briefing context.

A naive reader is an intelligent reader who has NOT been briefed. They don't know what dataset, schema, or system was used. They don't know what the variables mean. They don't know the analysis methodology. They are reading the artifact cold.

The naive-reader prompt is **structurally distinct** from every other role's prompt. Every other critic gets the data dictionary, the analysis code, the verification data, the original brief, the version history. The naive reader gets ONLY the artifact text.

That structural distinction is what makes it work.

## Why this exists

Briefed critics auto-translate jargon, codes, and internal references in their heads — because their prompt told them what those things mean. The result: defects that depend on the audience not having the briefing become invisible to every briefed critic, because each critic silently fills in the missing context. A code used as the grammatical subject of a claim ("metric-X is excited about the new release") reads as nonsense to an unbriefed reader, but reads as fine to a critic who has been told what metric-X measures.

The naive reader is the first lens that doesn't get the translation key. It is a structural fix, not a calibration tweak. You cannot patch the briefed critics to "be naive" — that would defeat what makes them useful (they need the briefing to audit the math, the methodology, the rubric). The fix is to add a separately-prompted lens whose context is intentionally stripped.

## When to use

- **Always.** This is the structural recommendation. Every round should include at least one stripped-context lens.
- Especially before shipping. The naive reader is the cheapest insurance against context-blindness defects.
- Especially when convergence-judge says SHIP. False convergence is the failure mode this role exists to catch.
- NOT useful for: artifacts whose audience IS the producer's collaborator (internal-team RFCs, code review on a tightly-coupled module). In those cases the briefed critics ARE the audience.

## Prompt template

The full prompt is `prompts/stripped-context.md`. Use it verbatim as the system prompt. Do NOT compose it with `prompts/neutral.md` — composing the two defeats the strict context-stripping that makes this role work.

The orchestrator handles this branch automatically:

```python
def load_critic_prompt(name: str) -> str:
    if name == "naive-reader":
        return (PROMPTS_DIR / "stripped-context.md").read_text()
    # ... briefed critics get neutral.md + the role lens
```

## What it catches well

- **Jargon used as the grammatical subject of claims.** When a code or label is used as if it were a person or a thing ("X-7 is excited about the release"), an unbriefed reader cannot parse the sentence. Briefed readers auto-translate.
- **Code/variable names that appear before they are defined.** A new abbreviation introduced mid-artifact with no inline definition.
- **Internal version references.** "v1 chart" / "the prior draft said" — the audience doesn't know what those refer to.
- **Analyst scratchpad leaks.** Raw variable dumps, list-stringified objects, code-language fragments that read like debug output.
- **Forward references that don't reduce friction.** "see slide 4" / "see section 8" used in a way that breaks the cold read.
- **Symbols / shorthand that pile up.** Statistical notation that the audience may not have a legend for.

## What it misses

- **Math errors.** Naive reader has no source data; can't verify arithmetic. If a slide combines two response categories incorrectly (claims one number when the actual sum is different), naive reader will treat the wrong arithmetic as parseable text. Convergence-judge or quant-rigor catches that class.
- **Methodological defects.** No analysis context.
- **Lane / role appropriateness.** No role expectations.
- **Subtle hedging / rhetorical issues.** Naive reader catches "this didn't make sense"; communication catches "this hedged wrong."

## Anti-pattern

- **Letting the naive-reader prompt drift toward "be a smart critic."** The role's value is the strict context-stripping. Adding any context (even "you're a smart reader so you can probably figure out what the codes mean") defeats the purpose.
- **Treating its findings as low-priority because they're "just communication issues."** They are not. A code-as-subject defect is a class of error; multiple instances will ship if not caught. Promote naive-reader findings tagged HIGH to P0 by default.
- **Running naive-reader once and assuming all defects of this class are caught.** Each round may surface new ones. The fix is to run naive-reader every round, not to rely on a one-shot pre-ship gate.

## Calibration notes

- Cheap. ~1 lane, ~60s wall-clock, ~14KB prompt at most.
- Generalizes beyond decks. Any document written for an internal audience (jargon, code names, version refs, analyst scratchpad) will accumulate context-blindness defects that internal critics normalize. The naive reader is the structural fix.
- Best paired with convergence-judge. Convergence-judge says "the critics agree we're done"; naive-reader says "the audience can't read this." Both lenses together are the structural fix to the false-convergence trap.

## Future direction

A stronger version of the naive reader would be a different model entirely (e.g., a different vendor than the briefed critics), with stripped context — full reasoning-diversity orthogonality. The current implementation is the cheap version: same model, stripped prompt. The stronger version is left as an exercise.
