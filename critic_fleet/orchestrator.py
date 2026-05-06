"""
Reference orchestrator for critic-fleet.

This is intentionally minimal — a runnable starting point, not a production
system. No retries, no rate-limit handling, no fancy error recovery. Fork it
and add what you need.

Flow:
  1. Load the artifact text.
  2. Load the chosen critic prompts (system prompts) from prompts/critics/.
  3. Fire all critic calls concurrently against the Anthropic API.
     The artifact is the user message, with cache_control=ephemeral so the
     N critics share one prompt-cache hit on the largest input.
  4. Pass all critic outputs to the arbiter (see arbiter.py) for synthesis.
  5. Write findings.json.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable

from anthropic import AsyncAnthropic

from .arbiter import run_arbiter

# Default model. Sonnet is fast and cheap; swap to opus for higher-stakes runs.
DEFAULT_MODEL = "claude-sonnet-4-5"
DEFAULT_MAX_TOKENS = 4096

REPO_ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = REPO_ROOT / "prompts"
CRITICS_DIR = PROMPTS_DIR / "critics"


@dataclass
class CriticResult:
    name: str
    output: str
    error: str | None = None


def load_critic_prompt(name: str) -> str:
    """Load a critic role prompt by name (e.g. 'hiring-manager')."""
    if name == "naive-reader":
        # The naive-reader uses the stripped-context prompt as its system
        # prompt. It does NOT inherit the neutral prefix — the whole point
        # is that the briefing is stripped.
        return (PROMPTS_DIR / "stripped-context.md").read_text()
    role = (CRITICS_DIR / f"{name}.md").read_text()
    neutral = (PROMPTS_DIR / "neutral.md").read_text()
    return f"{neutral}\n\n---\n\n{role}"


async def call_critic(
    client: AsyncAnthropic,
    name: str,
    system_prompt: str,
    artifact: str,
    model: str,
    max_tokens: int,
) -> CriticResult:
    """Run one critic. The artifact is cached so all N critics share the read."""
    try:
        resp = await client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Below is the artifact to critique. Apply your "
                                "lens; output your section as plain markdown.\n\n"
                                "─────────  ARTIFACT  ─────────\n\n"
                                f"{artifact}"
                            ),
                            "cache_control": {"type": "ephemeral"},
                        }
                    ],
                }
            ],
        )
        text = "".join(
            block.text for block in resp.content if getattr(block, "type", None) == "text"
        )
        return CriticResult(name=name, output=text)
    except Exception as e:  # reference impl: surface, don't retry
        return CriticResult(name=name, output="", error=f"{type(e).__name__}: {e}")


async def run_round(
    artifact_path: Path,
    critic_names: Iterable[str],
    model: str = DEFAULT_MODEL,
    max_tokens: int = DEFAULT_MAX_TOKENS,
) -> dict:
    artifact = artifact_path.read_text()
    client = AsyncAnthropic()

    # Fire all critics concurrently.
    tasks = [
        call_critic(
            client=client,
            name=name,
            system_prompt=load_critic_prompt(name),
            artifact=artifact,
            model=model,
            max_tokens=max_tokens,
        )
        for name in critic_names
    ]
    critic_results: list[CriticResult] = await asyncio.gather(*tasks)

    # Synthesize via arbiter.
    arbiter_output = await run_arbiter(
        client=client,
        critic_results=[(r.name, r.output) for r in critic_results if not r.error],
        model=model,
        max_tokens=max_tokens * 2,
    )

    return {
        "artifact": str(artifact_path),
        "model": model,
        "critics": [asdict(r) for r in critic_results],
        "arbiter": arbiter_output,
    }


def cli() -> None:
    parser = argparse.ArgumentParser(
        prog="critic-fleet",
        description="Parallel multi-lens LLM critic pipeline.",
    )
    parser.add_argument(
        "--artifact", required=True, type=Path, help="Path to the artifact text file."
    )
    parser.add_argument(
        "--critics",
        nargs="+",
        default=[
            "hiring-manager",
            "quant-rigor",
            "communication",
            "naive-reader",
            "convergence-judge",
        ],
        help="Critic role names (filenames in prompts/critics/, minus .md).",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    parser.add_argument("--out", type=Path, default=Path("findings.json"))
    args = parser.parse_args()

    if not args.artifact.exists():
        print(f"artifact not found: {args.artifact}", file=sys.stderr)
        sys.exit(1)

    result = asyncio.run(
        run_round(
            artifact_path=args.artifact,
            critic_names=args.critics,
            model=args.model,
            max_tokens=args.max_tokens,
        )
    )
    args.out.write_text(json.dumps(result, indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    cli()
