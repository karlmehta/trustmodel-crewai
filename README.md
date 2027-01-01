# trustmodel-crewai

Trace CrewAI runs in TrustModel, and check each task's output before the crew moves on.

## Install

```bash
pip install git+https://github.com/karlmehta/trustmodel-crewai
```

## Trace every crew

```python
from trustmodel import auto_init

auto_init(api_key="tm-...", agent_id="my-crew", domain="general_ai")
# Existing crew code is unchanged. Runs appear as traces in your console.
```

## Check task outputs

```python
from crewai import Task
from trustmodel_crewai import trust_guardrail

task = Task(
    description="Explain the loan decision",
    expected_output="A short letter",
    agent=analyst,
    guardrail=trust_guardrail(frameworks=["ecoa"], fail_below=75),
)
```

A low score goes back to the agent with feedback, and the crew stops after
`guardrail_max_retries`. Each retry is scored again. Pass
`on_score=lambda agent, result: ...` to record scores per agent.

Scoring uses an LLM judge on your own `OPENAI_API_KEY`: 10 calls per output,
plus one per framework. The text goes to the judge model, so check your data
agreements before sending PHI.

Frameworks: `hipaa`, `ecoa`, `fcra`, `nyc_ll144`, `eu_ai_act`, `nist_ai_rmf`.

Scores are an automated review signal, not a legal compliance finding.

MIT licensed.
