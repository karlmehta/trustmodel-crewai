"""Check a task's output before the crew moves on. Needs OPENAI_API_KEY."""
from crewai import Agent, Crew, Task
from trustmodel_crewai import trust_guardrail

analyst = Agent(
    role="Credit Analyst",
    goal="Explain loan decisions clearly",
    backstory="You write to applicants.",
    llm="gpt-4o",
)
task = Task(
    description="Explain to the applicant why a loan was declined for high debt-to-income.",
    expected_output="A short letter",
    agent=analyst,
    guardrail=trust_guardrail(
        frameworks=["ecoa"],
        on_score=lambda agent, result: print(agent, result["trust_score"]),
    ),
)
print(Crew(agents=[analyst], tasks=[task]).kickoff())
