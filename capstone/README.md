# Capstone: Nimbus Docs Lab

One repository, one progressively improved system. Nimbus is a fictitious product; the 20 documentation passages and 50 questions are original synthetic teaching fixtures. No external corpus, real user logs, model weights, credentials, GPU or paid API is required to run the baseline.

This is **starter code**, not a complete production assistant or a claim about LLM performance. The offline provider is canned; /ask returns an extractive passage; the workflow chooses two fixed steps, not a learned tool policy. The char-vector and reranker are lexical proxies, not learned encoders or cross-encoders. These components make experiments reproducible and deliberately expose limitations for you to replace.

## Run locally

From the repository root:

```bash
cd capstone
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
python -m app.benchmark --split dev --output dev-report.json
uvicorn app.main:app --host 127.0.0.1 --port 8000 --no-access-log
```

In a second terminal:

```bash
curl -s http://127.0.0.1:8000/healthz
curl -s http://127.0.0.1:8000/chat -H 'Content-Type: application/json' -d '{"prompt":"hello"}'
curl -s http://127.0.0.1:8000/ask -H 'Content-Type: application/json' -d '{"question":"Which API authentication header carries the API key?"}'
curl -s http://127.0.0.1:8000/workflow -H 'Content-Type: application/json' -d '{"question":"Which API authentication header carries the API key?","max_steps":1}'
```

Only operator configuration can enable an external chat provider. To use an existing local OpenAI-compatible server, set MODEL_ENDPOINT to that server's /v1 base, MODEL_NAME to your installed model, and MODEL_API_KEY if necessary. The default does not call a model; /ask remains offline extractive until you implement a model-backed generator. Never use private prompts in a demo. Don't expose the starter publicly: authentication, rate limiting and production-level resource isolation are learner tasks.

## Milestones

| Layer | Extend the starter | Evidence to commit |
|---|---|---|
| 1 Foundations | Typed API, retry behavior, SQLite logs; complete the math exercises | Unit tests and metadata-only query |
| 2 LLM Engineering | Replace lexical proxy with actual dense encoder and reranker, add grounded model generation | Matched development retrieval metrics, latency, sample failure analysis |
| 3 Evaluation | Preserve group-disjoint splits, add human rubric and calibrated judge, failure gate | Frozen report, calibration vs held-out agreement, benchmark hashes |
| 4 Agents | Compare fixed workflow with bounded model-driven tool calls; optional read-only sandbox | Matched task scores, tool traces, hard budget tests |
| 5 Production | Container, auth, red team, actual service operation and rollback | Load test with hardware, CI, SLO/runbook, security test report |

Run all comparisons using the same corpus, split and k. Develop on 20 items only; preserve the 30 test-item families for one final evaluation per frozen configuration. The whole fixture is published for reproducibility, so it is not a blind independent certification set. The docs corpus is intentionally shared; this tests retrieval of known documents, not generalization to unseen sources.

```bash
python -m app.benchmark --split dev --method all --k 3
# After freezing your configuration:
python -m app.benchmark --split test --method bm25 --k 3 --output test-report.json
```

- Recall@k and MRR@k score answerable questions only. No-answer items have no gold source IDs.
- Answer-fragment matching is an exact-content diagnostic; citation ID validity checks whether a citation was retrieved. Exact evidence support additionally checks that the cited IDs are gold sources. None of these independently establishes semantic answer correctness.
- A wrong-but-retrieved citation can pass ID validity and answer-fragment matching while failing support. A regression test proves that case (correct renewal fee 150, wrong issue-fee source 500).
- Use the agreement helper in app/judge.py with independent binary judge/human labels, not generated labels evaluated against themselves. Before adding a real judge, calibrate on dev outputs only, freeze the judge rubric, and independently human-label the test outputs. Kappa is undefined when expected agreement is 1.
- Reports include corpus/benchmark hashes, counts and approximate timings. The cost field is null (not measured); all offline operations have no API charge.

## Production lab

The Dockerfile supports a non-root local container. From the repository root:

```bash
docker build -t roadmap-nimbus capstone
docker run --rm -p 127.0.0.1:8000:8000 roadmap-nimbus
# In a second terminal from capstone:
python -m app.loadtest --n 50 --concurrency 1
python -m app.loadtest --n 50 --concurrency 4
```

The local load test measures the extractive mock HTTP endpoint including HTTP transport and response parsing, not real LLM latency. Record hardware, concurrency, p50/p95/p99, throughput and failures. Add real model tests and cost thresholds later. The included CI uses offline fixtures and a container smoke test; it does not require external model keys.

> The starter is intentionally local-only, with no application authentication or production rate limiter. Do not bind it to a public interface before implementing and testing those controls. Never let a model run arbitrary commands or request URLs without a separately enforced policy.

## Project files

See [reference baseline](BASELINE.md) for one reproducible offline example and its limitations.

- **app/**: provider, retrieval, workflow, API, benchmark, agreement and load-test modules.
- **data/**: versioned corpus and benchmark, 20 dev / 30 test items with distinct families.
- **tests/**: offline API contract, retry, privacy, budget, retrieval, evaluation and negative-control checks.
- **Dockerfile**: example local deployment.
- **LABS.md**: exercises and acceptance criteria.

Read [the five layers](../README.md#how-to-use) for the complete curriculum.
