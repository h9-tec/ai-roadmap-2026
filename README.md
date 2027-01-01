# AI Roadmap 2027

<p align="center">
  <img src="assets/cover.svg" alt="AI Roadmap 2027: from software developer to applied LLM engineer in five layers" width="100%">
</p>

<p align="center">
  <a href="00-start-here.md"><img alt="Start here" src="https://img.shields.io/badge/start-here-f1f5f9?style=flat-square&labelColor=1c1f26"></a>
  <img alt="5 layers" src="https://img.shields.io/badge/layers-5-eb6834?style=flat-square&labelColor=1c1f26">
  <img alt="About 25 weeks" src="https://img.shields.io/badge/path-~25%20weeks-6250d6?style=flat-square&labelColor=1c1f26">
  <a href="capstone/README.md"><img alt="Offline starter lab" src="https://img.shields.io/badge/capstone-offline%20starter-1baf7a?style=flat-square&labelColor=1c1f26"></a>
  <a href="LICENSE"><img alt="License CC BY 4.0" src="https://img.shields.io/badge/license-CC%20BY%204.0-2a78d6?style=flat-square&labelColor=1c1f26"></a>
</p>

A project-first roadmap for **people who already program** and want to build, evaluate, and operate reliable LLM applications. It is an applied AI engineering path, not a complete machine-learning research or model-training curriculum. In the [2026 US LinkedIn ranking](https://www.linkedin.com/pulse/linkedin-jobs-rise-2026-25-fastest-growing-roles-us-linkedin-news-dlb1c/), AI Engineer led growth; a [GulfTalent analysis summarized by Fast Company](https://fastcompanyme.com/news/ai-related-job-vacancies-in-the-gulf-nearly-triple-in-four-years/) also documents growing AI-related skill demand in the Gulf. These are market signals, not promises of employment. See [Careers](careers/README.md).

<p align="center">
  <img src="assets/route.svg" alt="Five layers: Foundations, LLM Engineering, Evaluation, Agents, Production" width="100%">
</p>

> Build the simplest working system first. Measure it before making it more complex.

## How to use

Read [Start here](00-start-here.md) and clone this repository, then open the [capstone starter](capstone/README.md). All five layers extend one service, a documentation assistant. Each layer has a milestone, learning resources, tests, and a concrete artifact to show. Start with the offline fixture; real APIs, hosted services and GPUs are optional and may incur charges.

| Layer | Weeks (~10 hrs/week) | Capstone milestone |
|---|---:|---|
| [1. Foundations](01-foundations/README.md) | ~4 | Typed API, provider adapter, metadata-only logs |
| [2. LLM Engineering](02-llm-engineering/README.md) | ~6 | Retrieval baseline and grounded answers |
| [3. Evaluation](03-evaluation/README.md) | ~4 | Fixed eval suite, held-out results, regression gate |
| [4. Agents](04-agents/README.md) | ~5 | Bounded tool-using assistant, compare to workflow |
| [5. Production (LLMOps)](05-production/README.md) | ~6 | Deploy, load test, secure and operate it |

Total: about 250 hours. The [12-week accelerated plan](00-start-here.md#12-week-sample-plan) assumes existing programming skills and about 20–22 hours/week; adjust to your pace. For deeper ML, math, training and fine-tuning, see [optional specialization](specializations/README.md).

## More

- [Capstone](capstone/README.md): runnable offline scaffold, fixed corpus, benchmark, unit and integration tests.
- [Careers](careers/README.md): role fit and limits of this roadmap.
- [Resources](resources.md): curated reading; free access to material is not the same as free cloud execution.
- [Contributing](CONTRIBUTING.md): propose changes and run the checks.

## License

This repository retains its existing [CC BY 4.0](LICENSE) license. The capstone is illustrative teaching material.
