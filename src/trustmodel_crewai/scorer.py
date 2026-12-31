"""Score CrewAI agent outputs and task callbacks for compliance."""
from __future__ import annotations
from typing import Any, Callable, Dict, List, Optional
import trustmodel


def score_crew_output(
    output: str,
    agent_name: Optional[str] = None,
    api_key: Optional[str] = None,
    frameworks: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Score a CrewAI agent output for compliance.

    Args:
        output: The agent's output text.
        agent_name: Optional agent name for tracking in TrustModel console.
        api_key: TrustModel API key.
        frameworks: Compliance frameworks (HIPAA, ECOA, FCRA, etc.).

    Returns:
        dict with trust_score, dimensions, flags, compliant.
    """
    client = trustmodel.Client(api_key=api_key)
    result = client.evaluate_text(
        text=output,
        frameworks=frameworks or ["HIPAA", "ECOA", "FCRA"],
        metadata={"agent_name": agent_name} if agent_name else None,
    )
    return result


def compliance_callback(
    frameworks: Optional[List[str]] = None,
    fail_below: int = 70,
    api_key: Optional[str] = None,
) -> Callable[[str], str]:
    """Create a CrewAI task callback that gates on TrustScore.

    Usage::

        from crewai import Task
        from trustmodel_crewai import compliance_callback

        task = Task(
            description="Analyze this loan application",
            callback=compliance_callback(frameworks=["ECOA", "FCRA"], fail_below=70),
        )
    """
    client = trustmodel.Client(api_key=api_key)
    _frameworks = frameworks or ["HIPAA", "ECOA", "FCRA"]

    def _callback(output: str) -> str:
        result = client.evaluate_text(text=output, frameworks=_frameworks)
        score = result.get("trust_score", 100)
        if score < fail_below:
            flags = result.get("flags", [])
            raise ValueError(
                f"Compliance gate failed: TrustScore {score} < {fail_below}. "
                f"Flags: {flags}"
            )
        return output

    return _callback
