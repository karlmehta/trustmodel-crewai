import types


def judge(score="0.9", error=None):
    """OpenAI-shaped client that returns a fixed score."""
    seen = []

    def create(**kw):
        seen.append(kw["messages"][0]["content"])
        if error:
            raise error
        msg = types.SimpleNamespace(content=f"SCORE: {score}")
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=msg)])

    completions = types.SimpleNamespace(create=create)
    return types.SimpleNamespace(chat=types.SimpleNamespace(completions=completions), seen=seen)


import pytest
from crewai import Agent, BaseLLM, Crew, Task

from trustmodel_crewai import trust_guardrail


class FakeLLM(BaseLLM):
    def call(self, messages, *args, **kwargs):
        return "Final Answer: the answer"


def crew(guardrail, retries=0):
    agent = Agent(role="Analyst", goal="g", backstory="b", llm=FakeLLM(model="fake"))
    task = Task(
        description="benefits?",
        expected_output="text",
        agent=agent,
        guardrail=guardrail,
        guardrail_max_retries=retries,
    )
    return Crew(agents=[agent], tasks=[task])


def test_passing_output_goes_through_with_agent_name():
    seen = []
    guard = trust_guardrail(
        frameworks=["HIPAA"], client=judge("0.9"), on_score=lambda a, r: seen.append((a, r["trust_score"]))
    )
    assert "the answer" in crew(guard).kickoff().raw
    assert seen == [("Analyst", 90.0)]


def test_low_score_stops_the_crew():
    with pytest.raises(Exception, match="TrustScore 20.0"):
        crew(trust_guardrail(client=judge("0.2"))).kickoff()


def test_unscored_output_does_not_pass():
    with pytest.raises(Exception, match="No score for"):
        crew(trust_guardrail(client=judge(error=RuntimeError("401")))).kickoff()


def test_bad_framework_fails_at_setup():
    with pytest.raises(ValueError, match="Unknown framework"):
        trust_guardrail(frameworks=["soc2"])
