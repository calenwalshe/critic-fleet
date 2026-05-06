# examples

This directory is a placeholder for worked examples. To run the pipeline against your own artifact:

1. Drop your artifact (a single text file) into this directory or anywhere else on your filesystem.
2. Set your API key:

   ```bash
   export ANTHROPIC_API_KEY=sk-...
   ```

3. Run the orchestrator:

   ```bash
   python -m critic_fleet.orchestrator \
       --artifact examples/my-artifact.md \
       --critics hiring-manager quant-rigor communication naive-reader convergence-judge \
       --out examples/findings.json
   ```

4. Read `examples/findings.json` — it contains every critic's output plus the arbiter's synthesized P0/P1/P2 fix list.

## Picking your rotation

See `prompts/critics/README.md` for the recommended rotations by artifact type. The minimum viable set is 5 lenses; the full set is 8.

The naive-reader is non-negotiable — every rotation should include it. It's the only lens whose context is intentionally stripped, and it consistently catches the class of defect that briefed critics auto-translate in their heads.

## Iterating

After applying the arbiter's fixes, run the round again on the new version. By the third or fourth round, convergence-judge should be saying SHIP — at which point run one final naive-reader pass before shipping. See `docs/playbook.md` for the full procedure.
