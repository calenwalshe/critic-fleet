# critics — the 8 roles

Each role is a structured lens on the artifact. The roles are intentionally non-overlapping; if two roles converge on the same finding, that's a high-confidence P0. If they conflict, the arbiter resolves.

## When to use which

| Artifact type          | Recommended rotation |
|------------------------|----------------------|
| Hiring/exec deck       | hiring-manager, quant-rigor, communication, prose-density, spock, naive-reader, convergence-judge |
| Research write-up      | quant-rigor, spock, adversary, naive-reader, convergence-judge, communication |
| Product PRD / strategy | hiring-manager (as exec), communication, adversary, naive-reader, prose-density |
| Code review / RFC      | quant-rigor (as code-rigor), adversary, prose-density, naive-reader |

The minimum viable rotation is **5** (hiring-manager + quant-rigor + communication + naive-reader + convergence-judge). The full-fat rotation is **8** (the above + prose-density + spock + adversary).

## The 8 roles in one line each

- **hiring-manager** — Will this advance the candidate / land for the exec? Catches embarrassments and lane violations.
- **quant-rigor** — Is the math right? Catches binning bugs, missing CIs, unjustified inferential leaps.
- **communication** — Does the headline land? Tests h1/h2 as claims-not-labels, hedging quality, 30-second exec read.
- **prose-density** — Is the artifact appropriately tight? Catches bloat, sentences > 25 words, redundant caveats.
- **spock** — Does the finding actually matter? Practical-significance audit — would the recommendation flip at -20%?
- **adversary** — Are we reviewer-chasing? Audits the prior critic rounds for over-finding and shared blind spots.
- **convergence-judge** — Is the artifact genuinely converged or oscillating? Meta-lens — should we ship or run another round?
- **naive-reader** — Does this land for an unbriefed reader? Stripped-context lens; structurally distinct from the others.

## What's in each file

Each `<role>.md` in this directory contains:

1. **Role** — 1-line description.
2. **When to use** — which artifact types benefit.
3. **Prompt template** — the full reusable prompt, parametrized.
4. **What it catches well** — the role's specific strength.
5. **What it misses** — the role's known blind spots.
6. **Anti-pattern** — how this role goes wrong if mis-prompted.

The naive-reader file is the load-bearing one — read it first if you only have time for one. It is the only lens whose prompt strips the briefing context, and it consistently catches the class of defect that briefed critics auto-translate in their heads.
