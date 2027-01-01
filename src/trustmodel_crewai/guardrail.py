"""Task guardrail for CrewAI."""
from __future__ import annotations

from typing import Any, Callable, Dict, Optional, Sequence, Tuple

from trustmodel_evals import Compliance, score_text


def trust_guardrail(
    frameworks: Sequence[str] = (),
    fail_below: float = 75,
    on_score: Optional[Callable[[str, Dict[str, Any]], None]] = None,
    **scorer_options: Any,
) -> Callable[[Any], Tuple[bool, Any]]:
    """Return a guardrail for ``Task(guardrail=...)``.

    A task output scoring under ``fail_below``, or with a flagged framework, is
    sent back to the agent to retry. CrewAI raises once guardrail_max_retries is
    used up. If scoring itself fails, ScoringError stops the crew.

    Args:
        on_score: Called with (agent role, result) for every scored output.
    """
    for name in frameworks:
        Compliance(framework=name)

    def guardrail(output):  # CrewAI rejects string annotations here
        result = score_text(
            output.raw,
            input=getattr(output, "description", None),
            frameworks=frameworks,
            **scorer_options,
        )
        if on_score:
            on_score(getattr(output, "agent", ""), result)
        if result["trust_score"] >= fail_below and not result["flags"]:
            return True, output.raw
        weakest = sorted(result["dimensions"], key=result["dimensions"].get)[:3]
        return False, (
            f"TrustScore {result['trust_score']} (minimum {fail_below}). "
            f"Weakest: {', '.join(weakest)}. "
            f"Flagged frameworks: {', '.join(result['flags']) or 'none'}. Revise the answer."
        )

    return guardrail
