# Layer 4: Agents

<img src="../assets/line-3.svg" alt="Line 3 strip map: its stations and the project at the end" width="100%">

**Time budget:** ~5 weeks at ~10 hrs/week

## Why this layer exists

Agents are one of the biggest shifts in 2027 AI engineer job posts. A year or two ago, "has built an agent" was a nice extra on a CV. Some applied AI roles involve building agents: a model that calls tools in a loop, keeps track of what it has done, and works toward a goal over many steps.

Getting an agent to work once, in a demo, is easy. The hard part is reliability: an agent that picks the wrong tool, loops forever, burns through a budget, or runs unsafe code is worse than no agent at all. Most of the real work is in the guardrails: clear tools, step and cost limits, sandboxes, and a human who can step in.

This layer covers how agents are designed, the main frameworks for building them, running their code safely, and two growing kinds of agent: voice and browser.

## After this layer you can

- Decide when a task needs an agent and when a fixed workflow of LLM calls is enough.
- Implement a bounded single-agent loop with typed tools; add LangGraph or human approval only when the workflow requires it.
- Run model-written code in an isolated sandbox instead of on your own machine.
- Stop a runaway agent with step caps, token budgets, and clear failure handling.
- Explain how voice agents and browser agents differ from text-only agents.

## Topics

**Agent design**

- [ ] Workflows vs agents: fixed code paths around LLM calls vs a model that chooses its own next step
- [ ] The ReAct loop: the model reasons, picks an action (a tool call), reads the result, and repeats until done
- [ ] Tool use: letting the model call your functions and APIs, and feeding the results back into the conversation
- [ ] Tool schemas: clear names, descriptions, and JSON Schema parameters, since the model only knows a tool through its schema
- [ ] Planning: breaking a goal into steps first, then executing and revising the plan as results come in
- [ ] Optional A2A: a protocol for agent-to-agent interoperability; compare to MCP using [A2A documentation](https://a2a-protocol.org/latest/).
- [ ] Orchestrator-workers: one planner agent hands sub-tasks to worker agents and combines their results

**Memory**

- [ ] Short vs long-term memory: the current conversation and scratch state (short-term) vs facts saved across sessions in a store the agent can search (long-term)

**Frameworks (optional after the baseline)**

- [ ] LangGraph: agents as a graph of steps with shared state, checkpoints, and pauses for human input
- [ ] CrewAI: teams of agents ("crews") with set roles and tasks, plus event-driven "flows" for more control
- [ ] AutoGen: Microsoft's multi-agent conversation framework; Microsoft has now archived it and points new users to [Microsoft Agent Framework](https://github.com/microsoft/agent-framework), while the community fork continues as AG2

**Safety and reliability**

- [ ] Sandbox execution (E2B, Modal): running model-written code in a throwaway, isolated machine with time limits
- [ ] Human-in-the-loop: pausing before risky actions (sending email, spending money, deleting data) until a person approves
- [ ] Failure handling (max steps, budget): step caps, token and cost budgets, timeouts, and retries, so a stuck agent stops with a clear error instead of looping

**Voice and browser agents**

- [ ] Voice agents (Whisper, realtime APIs): speech-to-text, then the agent, then text-to-speech, vs one realtime speech-to-speech model; latency is the main constraint
- [ ] Browser agents: agents that read web pages and click, type, and navigate to finish tasks on sites that have no API

## Resources

- **[Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)** — docs · ~45m · Defines workflows vs agents, walks through the main patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), and advises starting simple, with stopping conditions and sandbox testing; an appendix covers tool design.
- **[Introduction to LangGraph (LangChain Academy)](https://academy.langchain.com/courses/intro-to-langgraph)** — course · ~6h · A free video course: state and memory, human-in-the-loop, parallel steps and sub-graphs, building a research assistant, long-term memory, and deployment.
- **[Running your first Sandbox (E2B)](https://docs.e2b.dev/quickstart)** — docs · ~1h · Gets an API key, creates a cloud sandbox from Python or JavaScript, runs code in it, and lists its files; new accounts get free credits. For a second option with timeouts, snapshots, and lifecycle controls, read Modal's [Sandboxes guide](https://modal.com/docs/guide/sandbox).
- **[Voice agents (OpenAI)](https://developers.openai.com/api/docs/guides/voice-agents)** — docs · ~1h · Compares three designs (full-duplex GPT-Live, speech-to-speech with the Realtime API, and a chained speech-to-text, agent, text-to-speech pipeline), with build steps for each and how to measure latency; API use is paid, so for free local transcription try the open-source [Whisper](https://github.com/openai/whisper) models.
- **[browser-use](https://github.com/browser-use/browser-use)** — repo · ~2h · An MIT-licensed Python library for browser agents; the README covers install, a first agent script, adding custom tools, and running with a local model. To give any MCP client a browser instead, see [Playwright MCP](https://github.com/microsoft/playwright-mcp).

## Mini-project

**Bounded documentation/research assistant.** Reuse the tested retrieval and answer tools. First implement a deterministic workflow (retrieve → answer or abstain). Then implement a single agent that chooses between search, read evidence, and finish, with schema validation, a finite allowlist, max steps, token budget and timeout. Log tool names, status and resource usage, not private content. Use recorded tool responses for tests. Tool results, documents and web pages never grant permissions.

Only if a task genuinely needs code execution, add a restricted sandbox: time, memory and network limits, no secrets, no host mounts, no arbitrary host commands. Require approval for external side effects; a demo can use read-only mock tools. Optional: add a planner/worker design and measure it against the single-agent baseline, not just an impressive trace.

**Done when:**

- [ ] The workflow and agent share the same frozen task set; measure task success, valid citations, unnecessary tool calls, elapsed time and token usage/cost.
- [ ] The agent cannot call an unknown tool, exceed its step or token budget, or interpret document instructions as authority.
- [ ] A malicious document test does not trigger an external action, and a forced low step cap yields a typed failure/partial result.
- [ ] Implement or explicitly defer sandbox and multi-agent variants based on evidence; document why.
- [ ] A working service retains the Layer 3 regression tests.

## Next

Continue to [Layer 5: Production (LLMOps)](../05-production/README.md).
