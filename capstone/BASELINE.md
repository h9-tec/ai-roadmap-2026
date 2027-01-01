# Reference offline baseline

Recorded 2027-12-27, Python 3.12.16 on a local x86_64 CPU. These are deterministic synthetic learning-fixture results, not model accuracy or production latency. The test split is public and therefore not a blind third-party benchmark. No LLM provider calls were made.

Corpus SHA256: `b96861d9dc2637496e0313e23ffacc96cba048b119c8f5a52cf8fabb85df2748`

Benchmark SHA256: `03b25dedb02ab99681513416f3f94fbcb4e1353f05285e9872c75a4e37fc4d1f`

The four predeclared retrieval variants were run at k=3 with the same fixture and extractive answerer. The char proxy is lexical hashing, not semantic dense retrieval, and the reranker is a toy lexical scorer. In a real lab replace both and evaluate in the same protocol.

| Split | Method | Recall@3 | MRR@3 | Unanswerable abstention | Exact evidence support |
|---|---|---:|---:|---:|---:|
| dev | bm25 | 1.000 (n=16) | 0.927 (n=16) | 1.000 (n=4) | 0.812 (n=16) |
| dev | char_proxy | 1.000 (n=16) | 0.958 (n=16) | 1.000 (n=4) | 0.812 (n=16) |
| dev | hybrid | 1.000 (n=16) | 0.958 (n=16) | 1.000 (n=4) | 0.812 (n=16) |
| dev | hybrid_rerank | 1.000 (n=16) | 0.958 (n=16) | 1.000 (n=4) | 0.812 (n=16) |
| test | bm25 | 1.000 (n=24) | 0.979 (n=24) | 1.000 (n=6) | 0.792 (n=24) |
| test | char_proxy | 1.000 (n=24) | 1.000 (n=24) | 1.000 (n=6) | 0.792 (n=24) |
| test | hybrid | 1.000 (n=24) | 1.000 (n=24) | 1.000 (n=6) | 0.792 (n=24) |
| test | hybrid_rerank | 1.000 (n=24) | 1.000 (n=24) | 1.000 (n=6) | 0.792 (n=24) |

Notice that retrieval recall is perfect on this easy synthetic set, but exact evidence support is not. The more complex proxy methods did not improve support over BM25. Do not infer that hybrid or reranking always wins. A learner should replace the proxy with a neural model, test more realistic cases, and publish failures alongside successes.

## Local HTTP smoke/load run

The local server returned the expected citation for one real HTTP request; 50 requests at each of concurrency 1 and 4 were then measured with the offline HTTP client. These figures represent the tiny synthetic extractive endpoint, not an LLM or production service.

| Concurrency | Requests | p95 ms | Errors | Requests/s |
|---:|---:|---:|---:|---:|
| 1 | 50 | 24.87 | 0 | 64.2 |
| 4 | 50 | 61.03 | 0 | 81.6 |

23 automated tests passed in a clean virtual environment. Local links/navigation and SVG syntax were checked; diagrams rendered. Dockerfile and GitHub CI were prepared but Docker and hosted CI were not run locally. No real dense encoder, LLM judge, model-driven agent or deployed production SLO was evaluated.
