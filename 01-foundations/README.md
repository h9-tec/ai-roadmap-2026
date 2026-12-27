# Layer 1: Foundations

<img src="../assets/line-1.svg" alt="Line 1 strip map: its stations and the project at the end" width="100%">

**Time budget:** ~4 weeks at ~10 hrs/week

## Why this layer exists

Read a few AI engineer job posts and the same basics show up every time: Python, SQL, Git, and building or calling web APIs. These are table stakes. The goal is to become comfortable with them before building production AI applications.

You do not need to train a model from scratch to build with LLMs. You do need a working picture of what happens inside one: text becomes tokens, tokens become vectors (embeddings), attention mixes them, and settings like temperature change what comes out. That picture is what lets you debug a bad answer later instead of guessing.

This layer gets you both: the everyday engineering tools and just enough model intuition.

## After this layer you can

- Write async Python that calls an HTTP API and handles slow or failed responses.
- Query a SQLite or Postgres database with joins and aggregates.
- Work in a Git repo with branches and pull requests.
- Build a small FastAPI service with typed request and response models.
- Explain tokens, embeddings, attention, temperature, loss and the train/test split in plain words.

## Topics

**Python**

- [ ] Virtual environments (`venv`) and installing packages with `pip`
- [ ] Type hints for functions and data (`str`, `list[int]`, `dict`, optional values)
- [ ] `async` / `await`: what an event loop is and why it helps when waiting on network calls
- [ ] Making HTTP requests with `httpx` (sync and async clients, timeouts); see the [HTTPX async guide](https://www.python-httpx.org/async/)

**SQL**

- [ ] `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`
- [ ] Joins across two or more tables
- [ ] Aggregates: `COUNT`, `SUM`, `AVG`, `GROUP BY`
- [ ] Indexes: what they are and when a query needs one

**Git**

- [ ] Commit, branch, merge, and resolve a simple conflict
- [ ] The pull request flow: push a branch, open a PR, review, merge

**Testing and basic tooling**

- [ ] Python exceptions, logging with request IDs, environment configuration, dependency pinning.
- [ ] Unit tests with pytest; test a provider adapter with a fake response, a timeout and a failed request.

**FastAPI & REST**

- [ ] Routes and HTTP methods (`GET`, `POST`) and status codes
- [ ] Request and response models with Pydantic
- [ ] Background tasks (work that runs after the response is sent)
- [ ] Auth headers and API keys kept in environment variables, not in code
- [ ] Rate limits, and retrying failed calls with exponential backoff

**Applied math and ML intuition**

- [ ] Vectors, dot products, cosine similarity, matrix shapes; calculate a small example by hand.
- [ ] Probability distributions, softmax, sampling, means and percentiles.
- [ ] Supervised learning, train/validation/test splits, overfitting, loss and gradient descent; train a tiny classifier, report held-out precision/recall.
- [ ] Distinguish training, fine-tuning and inference; understand why a model may generate an incorrect answer.
- [ ] Self-supervised next-token training, cross-entropy, forward pass, logits and decoding; inspect token IDs and sample a small example.

**LLM intuition**

- [ ] Tokens: how text is split up, and why token counts drive cost and limits; inspect token IDs using a real tokenizer
- [ ] Embeddings: words and passages as vectors, where similar meaning means nearby vectors
- [ ] Attention: how each token looks at the other tokens to build context
- [ ] Sampling settings: temperature and top-p, and what changes when you raise or lower them

## Resources

- **[The Python Tutorial](https://docs.python.org/3/tutorial/)** — docs · ~10h · The official tour of the language, including virtual environments and packages; focus on chapters 3-9 and 12 (venv).
- **[SQLBolt](https://sqlbolt.com/)** — course · ~3h · Short interactive lessons in the browser that take you from `SELECT` to joins and aggregates.
- **[Pro Git](https://git-scm.com/book/en/v2)** — docs · ~6h · The free official Git book; chapters 1-3 and 6 cover daily use, branching, and GitHub pull requests.
- **[FastAPI Tutorial - User Guide](https://fastapi.tiangolo.com/tutorial/)** — docs · ~8h · Step-by-step official guide to routes, Pydantic models, and background tasks; its "Concurrency and async / await" page is a clear intro to async.
- **[Transformers, the tech behind LLMs (3Blue1Brown)](https://www.youtube.com/watch?v=wjZofJX0v4M)** — video · ~30m · A visual walk through tokens, embeddings, and attention (with a brief look at temperature); for top-p, follow up with Hugging Face's [How to generate text](https://huggingface.co/blog/how-to-generate).

## Mini-project

**Typed API for the shared documentation assistant.** Start with the [capstone](../capstone/README.md), not a new repository. Run its offline mock provider, inspect the typed FastAPI endpoint, extend the provider adapter to support an open model through a local OpenAI-compatible server or optional external API. Retry only transient errors with bounded exponential backoff. Add a SQLite table that stores request ID, status, elapsed time and token counts when available. Do not store raw prompt or response content by default.

**Done when:**

- [ ] `POST /chat` returns a typed response; invalid requests return 422.
- [ ] A test simulates a timeout and a retryable 429; a permanent 400 is not retried.
- [ ] A query prints request counts and mean latency without storing user content.
- [ ] A small notebook or script computes a dot product, softmax and held-out classifier metric.
- [ ] The repo contains run instructions, tests and a versioned dependency file.

Math/ML reference: [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course). ML research requires additional study; see [specializations](../specializations/README.md).

## Next

Continue to [Layer 2: LLM Engineering](../02-llm-engineering/README.md).
