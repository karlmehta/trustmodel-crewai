"""Auto-instrument CrewAI crews with TrustModel scoring."""
from __future__ import annotations
from typing import List, Optional
import trustmodel


def instrument_crew(
    api_key: Optional[str] = None,
    agent_id: str = "crewai-agent",
    frameworks: Optional[List[str]] = None,
) -> None:
    """Auto-instrument: scores every CrewAI agent output with TrustModel.

    Call once before creating your Crew. Every agent task output is scored
    automatically. Scores appear in app.trustmodel.ai.

    Usage::

        from trustmodel_crewai import instrument_crew
        instrument_crew(api_key="tm-...", agent_id="my-crew")

        crew = Crew(agents=[researcher, writer], tasks=[task1, task2])
        result = crew.kickoff()
        # Each agent's output has been scored in TrustModel console.
    """
    trustmodel.auto_init(api_key=api_key, agent_id=agent_id, domain="general_ai")
