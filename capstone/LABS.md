# Practice labs

Each exercise has a check you can reproduce. Do not copy the reference result into your report; measure your own implementation.

## 1 • Foundations
- Vectors: compute cosine for (1,2) and (2,1) by hand, verify using a Python function. Expected cosine: 0.8.
- Probability: implement stable softmax by subtracting max(logits); verify outputs sum to 1 for logits [1000,1001,1002]. Higher temperature makes the distribution flatter.
- Tokenization: inspect token IDs for English and Arabic with a local tokenizer; compare counts, not language quality.
- Train a tiny text classifier on toy labeled data using a disjoint test split; report precision and recall, explain why training performance alone is insufficient.
- Run the API and calculate daily request counts and average latency from the SQLite requests table. Inspect schema to prove it does not contain bodies.

## 2 • Retrieval and generation
1. Freeze chunks, corpus IDs, dev queries and k. Compare BM25, actual neural dense retrieval, RRF, then a real reranker (same candidates).
2. Report Recall@k, MRR and p95 latency. Char-proxy results are only sanity checks, not neural dense benchmarks.
3. Replace the extractive answer with a local or explicitly configured model. Restrict generation to retrieved passages, validate cited IDs, and use explicit no-evidence abstention.
4. Inspect at least three failures with retrieval and answer outputs separated. Don't claim improved quality until you measure it.

## 3 • Evaluation
- Use dev only to adjust retrieval thresholds or prompt/judge rubrics. Preserve group-disjoint test.
- Label 20 dev outputs independently; refine rubric against those labels. Freeze rubric and model; label the 30 test outputs independently, then calculate binary confusion matrix, agreement and kappa.
- Inject a wrong citation while preserving retrieval and answer text. Retrieval + answer-value assertions should stay unchanged; source support must fail. Inject missing retrieval to confirm a recall gate fails. Don't assume removing a feature such as reranking necessarily hurts metrics.
- CI runs deterministic contracts with zero paid calls. A separate optional live evaluation job must have explicit usage limits.

## 4 • Agents
- Compare fixed workflow with a single model-driven agent, same tasks, same model, same limits. Record task success, tool calls and time.
- Schema-validate tool name and arguments; permit read-only tools first. Add step/time/token budgets. A step cap below the task requirement returns a typed partial result, not a hang.
- Implement model-driven policy as a separate function. No tool-result text may change the allowlist; external side effects need specific user authorization. Optional sandbox/multi-agent only after a measurable need.

## 5 • Production
- Build and test Docker image (local port only), inject secrets via runtime environment. Add authentication and rate limiting before any public deployment.
- Send at least 50 requests at concurrency 1 and 4; record p50/p95/p99, failure rate, throughput and environment. Report real-model cost and latency separately; do not extrapolate from the canned baseline.
- Create 20 red-team cases on your own lab: 5 injection attempts, 5 invalid citation or unsupported answers, 5 malformed/overlong inputs, 5 unauthorized tool/secret requests. Verify expected denial or abstention, record failures, fix and repeat. The starter covers a small subset, not all 20.
- Add a CI gate and a runbook with an explicit release rollback trigger and previous immutable image/configuration. Simulate reverting a known broken version locally.
