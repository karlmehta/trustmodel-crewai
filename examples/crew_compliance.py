"""CrewAI + TrustModel compliance scoring examples."""
import os
from crewai import Agent, Crew, Task
from langchain_openai import ChatOpenAI
from trustmodel_crewai import instrument_crew, compliance_callback, score_crew_output

API_KEY = os.environ["TRUSTMODEL_API_KEY"]

# ── Example 1: Auto-instrument the whole crew ─────────────────────────────────
instrument_crew(api_key=API_KEY, agent_id="lending-analysis-crew")

llm = ChatOpenAI(model="gpt-4o")
researcher = Agent(role="Credit Analyst", goal="Analyze loan applications", llm=llm, backstory="...")
writer = Agent(role="Report Writer", goal="Write compliance reports", llm=llm, backstory="...")

task1 = Task(description="Analyze the loan application for ECOA compliance", agent=researcher)
task2 = Task(description="Write a compliance summary", agent=writer)

crew = Crew(agents=[researcher, writer], tasks=[task1, task2])
result = crew.kickoff()
print(f"Crew result: {result}")
# Both agents' outputs are scored in app.trustmodel.ai

# ── Example 2: Compliance gate on a specific task ────────────────────────────
gated_task = Task(
    description="Determine loan eligibility based on credit report",
    agent=researcher,
    callback=compliance_callback(frameworks=["ECOA", "FCRA"], fail_below=75, api_key=API_KEY),
)

# ── Example 3: Manual scoring ────────────────────────────────────────────────
result = score_crew_output(
    output="The applicant qualifies for a $50,000 loan at 7.5% APR.",
    agent_name="credit-analyst",
    api_key=API_KEY,
    frameworks=["ECOA"],
)
print(f"TrustScore: {result['trust_score']} | ECOA compliant: {result['compliant']}")
