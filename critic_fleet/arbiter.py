"""
Arbiter step. Consumes the N critic outputs, returns a synthesized
P0/P1/P2 fix list with a one-line ship verdict.

Reference implementation — single API call, no retry.
"""
from __future__ import annotations

from pathlib import Path

from anthropic import AsyncAnthropic

ARBITER_PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "arbiter.md"


async def run_arbiter(
    client: AsyncAnthropic,
    critic_results: list[tuple[str, str]],
    model: str,
    max_tokens: int,
) -> str:
    if not critic_results:
        return "(no critic outputs to arbitrate)"

    system_prompt = ARBITER_PROMPT_PATH.read_text()

    blocks = []
    for name, output in critic_results:
        blocks.append(f"───── critic: {name} ─────\n\n{output.strip()}")
    user_text = (
        "Below are the outputs of "
        f"{len(critic_results)} parallel critics. Synthesize per the system prompt.\n\n"
        + "\n\n".join(blocks)
    )

    resp = await client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system_prompt,
        messages=[{"role": "user", "content": user_text}],
    )
    return "".join(
        block.text for block in resp.content if getattr(block, "type", None) == "text"
    )
