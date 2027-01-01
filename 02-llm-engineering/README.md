# Layer 2: LLM Engineering

<img src="../assets/line-2.svg" alt="Line 2 strip map: its stations and the project at the end" width="100%">

**Time budget:** ~6 weeks at ~10 hrs/week

## Why this layer exists

This is the core of AI engineering in 2027. Most of the work is not training models; it is getting a model that already exists to give reliable, useful answers inside a real product. That means good prompts, output your code can parse, and the right information in front of the model at the right time.

Retrieval-augmented generation (RAG) is a recurring applied engineering technique: search your own documents, hand the best passages to the model, and get an answer grounded in them. Deciding what goes into the model's context window has become its own discipline, called context engineering. And when you want a model to use your tools and data, the Model Context Protocol (MCP) is one standardized way to wire them in.

This layer covers all four: prompting and structured output, caching, context engineering with RAG, and MCP.

## After this layer you can

- Write prompts that return output matching a JSON Schema your code can validate.
- Use prompt caching to cut the cost and latency of long, repeated prompts.
- Decide what belongs in a model's context window and what it should fetch later with tools.
- Build a RAG pipeline with hybrid search and reranking that cites its sources.
- Expose your own tools and data to a compatible LLM app as an MCP server.

## Topics

**Prompting and structured output**

- [ ] System prompts, clear instructions, and a few good examples (few-shot prompting)
- [ ] Separating instructions from data with XML tags or clear sections
- [ ] Structured outputs: making the reply match a JSON Schema, then validating it in code
- [ ] Tool (function) calling: describing a function so the model can ask your code to run it

**Caching and cost**

- [ ] Prompt caching: reusing a stable prefix (system prompt, documents, tool definitions) to cut cost and latency
- [ ] Ordering a prompt so the parts that never change come first and the parts that change come last

**Context engineering**

- [ ] The context window as a limited budget: more tokens is not always better
- [ ] Just-in-time retrieval: giving the model tools to look things up instead of loading everything up front
- [ ] Long tasks: compaction (summarizing old turns) and notes kept outside the context window

**RAG**

- [ ] Embedding models: they turn text into vectors; pick one by quality on your text, languages, and cost, and embed documents and queries with the same model
- [ ] Chunking documents and storing their embeddings in a vector database such as Qdrant, Pinecone, or Weaviate
- [ ] Hybrid search: BM25 keyword scores plus vector similarity, merged with reciprocal rank fusion (RRF)
- [ ] Reranking: a second, slower model re-scores the top results before they reach the LLM
- [ ] Grounded answers: citing the source of each claim, and saying "I don't know" when nothing relevant was found
- [ ] Optional GraphRAG: test whether a knowledge graph of entities and relationships, stored in a graph database such as Neo4j, improves over plain chunk search on your evaluation set

**Protocols**

- [ ] MCP: hosts, clients, and servers, and the common server capabilities (tools, resources, prompts)
- [ ] Preview MCP vs agent-to-agent protocols; study A2A in Layer 4.

## Resources

- **[Prompting best practices (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)** — docs · ~2h · The living reference for clear instructions, examples, XML structure, output formatting, and tool use; for JSON Schema outputs, read OpenAI's [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs) guide, which also explains when to use function calling instead.
- **[Prompt caching (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)** — docs · ~1h · How cached prompt prefixes work: cache breakpoints, cache lifetimes, pricing, and what invalidates a cache, with worked examples.
- **[Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)** — docs · ~30m · Why context is a limited budget and how to spend it: lean prompts and tools, just-in-time retrieval, and compaction, notes, and sub-agents for long tasks.
- **[Hybrid Search with Reranking (Qdrant)](https://qdrant.tech/documentation/tutorials-basics/reranking-hybrid-search/)** — docs · ~2h · A hands-on tutorial that combines dense vectors with BM25 sparse vectors, merges them with RRF, then reranks with a ColBERT model; it runs on Qdrant Cloud, which has a free tier.
- **[Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)** — docs · ~2h · The official tutorial: a short tour of tools, resources, and prompts, then a small weather server (in Python or one of several other languages) connected to a desktop chat app.

## Mini-project

**Docs Q&A with citations, on the same API.** Index the starter's small synthetic documentation corpus. First build BM25 and save its ranking and latency. Then add normalized dense embeddings from a real local encoder, compare dense retrieval and RRF hybrid against BM25 on the development split, and add an optional reranker to the top candidates. The included char-vector proxy is useful for offline API/metric wiring only; it is not a neural embedding model. Use the same chunks, candidate limit and data across comparisons.

Return an answer with stable source IDs and explicit abstention when evidence is insufficient. Retrieved text is untrusted data; never execute its instructions. Validate citations against IDs actually retrieved and check evidence before returning an answer. Expose `ask_docs` via MCP once the baseline works; MCP integration is an extension, not a substitute for retrieval quality.

**Done when:**

- [ ] The development results table compares BM25, real dense, hybrid and hybrid+rerank using Recall@k, MRR, p95 retrieval latency, and cost/compute on the same queries.
- [ ] A result includes source IDs, source text supports the claim, and IDs belong to the returned retrieval set.
- [ ] Unanswerable and injection-like questions are tested, with abstention when required.
- [ ] Track the docs/index revision; rebuild it deterministically and write a unit test for ranking and a test for the API.
- [ ] Freeze the chosen configuration before the held-out evaluation in Layer 3. No expectation that every more complex method improves scores.

## Next

Continue to [Layer 3: Evaluation](../03-evaluation/README.md).
