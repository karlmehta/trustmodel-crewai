# trustmodel-crewai

**TrustModel + CrewAI — per-agent compliance scoring for multi-agent crews.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![TrustScore](https://trustmodel.ai/badge/trustmodel-crewai.svg)](https://trustmodel.ai/agents/trustmodel-crewai)

CrewAI is the most popular multi-agent orchestration framework. TrustModel scores every crew member's output independently — so you know which agent caused a compliance issue, not just the final output. HIPAA, ECOA, FCRA, EU AI Act.

## Quick Start

```bash
pip install trustmodel crewai
```

```python
from trustmodel import auto_init
from crewai import Crew, Agent, Task

auto_init(api_key="tm-...")  # detects CrewAI automatically

crew = Crew(agents=[researcher, writer], tasks=[task1, task2])
result = crew.kickoff()
# Every agent output scored independently:
# researcher: TrustScore 88 · writer: TrustScore 91
```

Or use as a task callback for a compliance gate:

```python
from crewai import Task
from trustmodel_crewai import compliance_callback

task = Task(
    description="Analyze this loan application",
    callback=compliance_callback(frameworks=["ECOA", "FCRA"], fail_below=70)
)
```

## Who uses this

- Teams building CrewAI systems for regulated industry workflows — per-agent TrustScore identifies which crew member had the compliance issue
- Enterprise teams deploying multi-agent systems for healthcare or finance — accountability layer showing regulators exactly which AI agent made which decision
- Platform teams building CrewAI-powered products for enterprise clients — compliance scoring embedded from day one

## Related

- [trustmodel-evals](https://github.com/karlmehta/trustmodel-evals) — Braintrust-compatible compliance scorers
- [trustmodel.ai/developers/crewai](https://trustmodel.ai/developers/crewai) — Full integration guide

---

Built with ❤️ by [TrustModel.ai](https://trustmodel.ai) — the AI Assurance Control Plane.
