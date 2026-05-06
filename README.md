# critic-fleet

A **parallel multi-lens LLM critic pipeline** for high-stakes written artifacts — decks, research write-ups, strategy memos, papers, RFCs.

## What it is

You drop an artifact in. The orchestrator fans out N **structurally diverse** critic prompts to the Claude API in parallel. Each critic reads through one specific lens (hiring-manager, quant-rigor, communication, naive-reader, etc.). An arbiter then synthesizes their findings into a P0 / P1 / P2 prioritized fix list with a one-line ship verdict.

## Why

A single critic, even a strong one, has predictable blindspots. So does a single critic on a revision loop — the model learns the artifact's private language and stops noticing what's already been silently approved.

The fix is **structural diversity, not more samples**. In particular:

- **Briefed critics** (with the data dictionary, the rubric, the supporting numbers) catch math errors, methodology holes, hedging slips.
- A **naive-reader** critic, with the briefing intentionally stripped, catches the things the briefed critics auto-translate in their heads — jargon used as the grammatical subject of a claim, internal version references in customer-facing prose, code names treated as common nouns.

The naive-reader is the load-bearing addition. Every other lens is briefed, so every other lens shares the same blindspot.

## How

1. Pick which critic prompts to run from `prompts/critics/` (5-8 is the typical rotation).
2. Set `ANTHROPIC_API_KEY` in your environment.
3. Point the orchestrator at your artifact:

   ```bash
   pip install -e .
   export ANTHROPIC_API_KEY=sk-...
   python -m critic_fleet.orchestrator \
       --artifact path/to/your/artifact.md \
       --critics hiring-manager quant-rigor communication naive-reader convergence-judge \
       --out findings.json
   ```

4. The orchestrator runs all critics concurrently, then runs the arbiter on their concatenated outputs. `findings.json` contains the structured fix list.

The artifact is sent once and reused via Anthropic prompt caching (`cache_control: ephemeral`) so the per-critic marginal cost is just the role prompt + the output, not another full re-read.

## Repo layout

```
critic-fleet-public/
├── README.md
├── LICENSE                # MIT
├── .gitignore
├── pyproject.toml
├── critic_fleet/
│   ├── __init__.py
│   ├── orchestrator.py    # async fan-out + arbiter, ~150 lines
│   └── arbiter.py
├── prompts/
│   ├── critics/           # 8 role prompts, one per lens
│   ├── neutral.md         # shared prefix for briefed critics
│   ├── stripped-context.md  # naive-reader's prompt — load-bearing
│   ├── anti-convergence.md  # don't re-flag, but bias toward flagging if uncertain
│   └── arbiter.md         # synthesis prompt
├── docs/
│   ├── methodology.md     # WHY each design choice
│   └── playbook.md        # HOW to run a round
└── examples/
    └── README.md          # drop your artifact in, run, see findings.json
```

## Swapping providers

This reference implementation targets the Anthropic API directly. The orchestrator is small and the abstraction surface is one async function (`call_critic`). Adapting to other vendors or a self-hosted model is a 30-line edit. The prompts themselves are model-agnostic — they're plain markdown role briefings.

## License

MIT. See `LICENSE`.
