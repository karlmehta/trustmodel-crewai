"""TrustModel per-agent compliance scoring for CrewAI."""
from .scorer import score_crew_output, compliance_callback
from .instrumentation import instrument_crew

__all__ = ["score_crew_output", "compliance_callback", "instrument_crew"]
__version__ = "0.1.0"
