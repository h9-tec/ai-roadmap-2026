# Start here

## Who this is for

This roadmap is for people who already write small programs and want to become applied AI engineers. You might be a student, backend developer, or analyst. It does not teach programming from absolute zero or qualify you to train frontier models.

## Prerequisites

- Write a small program with functions, loops and collections in any language; read a stack trace.
- Read technical English.
- Budget ~10 hours/week and use a laptop with Python 3.11+; no GPU or paid account is required for the offline starter.
- If programming is new to you, first complete [CS50P](https://cs50.harvard.edu/python/) or equivalent. Build a command-line program that reads JSON, validates inputs and writes results to a file, with three tests.

## How to study

1. Read the objectives and resource(s) that address your current blocker.
2. Extend the same [capstone starter](capstone/README.md) rather than making five unrelated demos.
3. Run the tests and fixed benchmark before and after each change. Record configuration, dataset version, quality, time and cost; do not tune on the held-out set.
4. Keep your repo public only if it contains no private data, API keys or proprietary documents. Record tradeoffs, failures and why you chose your architecture.

Use the starter's offline mode for a reproducible baseline. The deterministic fixture is not a trained model; replace components with real local or hosted models as you learn. Check usage caps before any cloud calls.

## 12-week sample plan

<img src="assets/planner.svg" alt="12-week plan: Foundations, LLM Engineering, Evaluation, Agents, Production" width="100%">

Accelerated option for experienced programmers, around 20–22 hours/week (~250 total). The normal path follows exactly the same order.

| Weeks | Layer | Milestone |
|---|---|---|
| 1–2 | 1. Foundations | Typed API, tests and logs |
| 3–5 | 2. LLM Engineering | BM25 baseline, dense/hybrid experiments, citations |
| 6–7 | 3. Evaluation | Develop, calibrate and freeze evaluation |
| 8–9 | 4. Agents | Compare bounded agent against non-agent workflow |
| 10–12 | 5. Production | Reproducible container, load test, safe release |

## If you already know…

| You already… | Start at |
|---|---|
| Know Python, SQL, Git and a web framework | [Layer 2](02-llm-engineering/README.md) |
| Have shipped a RAG app | [Layer 3](03-evaluation/README.md), before agents |
| Have a tested RAG service with reliable evals | [Layer 4](04-agents/README.md) |
| Want to train or research models | [Optional specializations](specializations/README.md), in addition to this path |

Ready? Go to [Layer 1](01-foundations/README.md).
