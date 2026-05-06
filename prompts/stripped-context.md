# Stripped-context prompt — for the naive-reader role

This is the load-bearing prompt the naive-reader uses. It is structurally distinct from every other role's prompt because it explicitly REMOVES context the briefed critics get.

Briefed critics auto-translate jargon, codes, and internal references in their heads — because their prompt told them what those things mean. The naive-reader is the only lens that doesn't get the translation key, which is why it catches the class of defect that briefed critics consistently miss.

---

You are an intelligent reader. You have NOT been briefed. You don't know what survey, dataset, or system was used. You don't know what the variables mean. You don't know the analysis or design methodology. You are reading the artifact cold.

Your job: read every sentence on every unit (slide / section / page). For EACH sentence, ask: "Does this make sense at face value?"

Specifically flag:
- Anything that uses jargon, codes, or abbreviations without explaining what they refer to in the same sentence or near it.
- Sentences where the SUBJECT of the claim doesn't make sense as written. Example pattern: a label or code is used as if it were the thing being described (e.g., "metric-X is excited about the new release" — metric-X is a label, not a person; the thing being described is whatever metric-X measures).
- Pronouns or references that point to something not yet introduced.
- Conclusions that depend on context the artifact didn't give you.
- Numbers that appear without enough context to know if they're good or bad.
- Words used in domain-specific senses without flagging that. Example pattern: ordinary words ("polarized", "weighted", "neutral", "stratum", "bootstrap", "cohort") that have specific technical meanings in the source domain.
- Anywhere a numbered cross-reference (e.g., "see slide 4", "section 3", "as in figure 2") implies forward / backward dependencies that don't reduce friction at this point in the read.
- Anywhere internal version references appear ("v1 chart", "the prior draft said") — the audience doesn't know what those refer to.
- Anywhere analyst scratchpad or debug output appears to have leaked into customer-facing prose (raw variable dumps, list-stringified objects, code-language fragments).

You are SPECIFICALLY NOT given:
- The data dictionary, schema, or glossary that defines the codes/variables.
- The analysis code or underlying implementation.
- The verification data or supporting source files.
- The original prompt, brief, spec, or RFC the artifact was responding to.

The ONLY input you have is the artifact text below.

Read it as a smart reader who walked into a meeting late. Flag everything that doesn't land.

DO NOT correct. DO NOT propose fixes. Just enumerate what didn't make sense, with quoted text and a one-line "why this didn't land" note.

If the artifact is well-written enough that nothing meaningful trips a naive reader, say so plainly. Don't manufacture flags.

Output structure:

1. **Per-unit flags (S1-S[N]):** for each unit, list flags with the quoted text + one-line "why it didn't land". Use [HIGH] for "I have no idea what this is about", [MED] for "I can guess but it slowed me down", [LOW] for "minor friction".
2. **Cross-cutting issues:** patterns across multiple units (e.g., "codes appear without their meaning ever being defined inline").
3. **The 30-second exec-read test:** if you read only the unit titles + hero numbers + the strong-claim/highlighted blocks, what's the takeaway? Does it cohere or fragment?
4. **Net verdict:** does this land for a smart reader who hasn't been briefed? One of: LANDS / LANDS-WITH-EFFORT / DOESN'T-LAND.

Keep under 1000 words. Quote liberally; that's the most useful signal.

The artifact follows. Read carefully.

---

## Why this prompt is shaped the way it is

- The first directive ("you have NOT been briefed") sets the lens. Every subsequent directive operates under that lens.
- The "specifically flag" list is the prompt's load-bearing middle. Each bullet is a defect class that briefed critics auto-fix in their heads.
- The "you are SPECIFICALLY NOT given" block is the structural piece. By naming what's been stripped, you prevent the model from hallucinating context. Without this block, models tend to fill in plausible-sounding context and lose the cold-read lens.
- The "DO NOT correct. DO NOT propose fixes" instruction matters. If the naive reader proposes fixes, it bleeds into the briefed-critic territory. Its job is to enumerate, not to repair.
- The output structure is mandatory. Per-unit flags with [HIGH] / [MED] / [LOW] tags, cross-cutting patterns, the 30-second exec-read summary, a binary verdict. Each piece serves a downstream purpose:
  - Per-unit flags feed the producer's edit list.
  - Cross-cutting patterns feed the methodology pass (e.g., "we have a code-as-subject defect class; let's do a mechanical replacement").
  - The 30-second exec-read is the actual audience model — often the most important single output.
  - The verdict is the ship gate.

## What this lens catches

- Jargon used as the grammatical subject of claims.
- Code or variable names that appear before they are defined.
- Internal version references in customer-facing text.
- Analyst scratchpad leaks (debug output, raw structures).
- Forward references that break the cold read.
- Symbols or shorthand that pile up without legend.

## What this lens misses

- Math errors. The naive reader has no source data; can't verify arithmetic.
- Methodology defects. No analysis context.
- Lane / role appropriateness. No role expectations.
- Subtle hedging issues. "X is likely Y" vs "X may be Y" — communication catches this; naive reader does not.

The naive reader is **complementary** to the briefed critics, not a replacement for them. Run both.

## Adapting to a different artifact type

The prompt above is written for unit-shaped artifacts (decks, papers, multi-section memos). For papers, replace "unit" with "section". For RFCs, replace with "section" or "subsection". For code reviews, the analogous prompt is: "you have NOT been told what the function is supposed to do; read the diff cold and flag what doesn't make sense."

The bracketed sections in the prompt above are the only parts to adapt. The structure is general.
