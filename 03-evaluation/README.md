# Layer 3: Evaluation

<img src="../assets/line-4.svg" alt="Line 4 strip map: its stations and the project at the end" width="100%">

**Time budget:** ~4 weeks at ~10 hrs/week

> If you invest in one skill this year, make it evaluation engineering: eval pipelines, LLM-as-a-judge, and golden datasets.

## Why this layer exists

Evaluation is a core engineering skill: changes need measurable evidence, independent of market forecasts.

The reason is simple. LLM output changes every time you touch a prompt, swap a model, or re-chunk your documents. Without evals you cannot tell whether a change made your product better or just different. An eval is a fixed set of inputs, a way to score the outputs, and a record of those scores over time, so every change is measured instead of guessed.

This layer covers building golden datasets, using an LLM as a judge and checking it against human labels, evaluating RAG, watching a live app with observability tools, and running evals on every commit.

## After this layer you can

- Turn a vague goal ("answers should be good") into success criteria you can measure.
- Build a golden dataset from real logs and hand-picked edge cases.
- Write an LLM judge and measure how often it agrees with human labels.
- Score a RAG pipeline on retrieval and answer quality separately.
- Run evals in CI so a change that makes things worse fails the build.

## Topics

**Eval basics**

- [ ] Success criteria: specific, measurable targets (accuracy, tone, refusal rate, latency) written down before you start changing prompts
- [ ] Eval pipelines: run a fixed set of inputs through your app, score every output, and store the scores with the prompt and model version
- [ ] Three ways to grade: code checks (exact match, regex, JSON valid), human review, and model grading; use the cheapest one that works
- [ ] Offline vs online evals: scoring a fixed dataset before release vs scoring live traffic after it

**Golden datasets**

- [ ] Golden datasets: a hand-checked set of inputs with expected outputs or grading notes, kept under version control
- [ ] Building a golden set from logs: sampling real user questions from traces, labeling them, and adding the failures you find
- [ ] Edge cases and synthetic inputs: ambiguous, off-topic, and adversarial questions, plus LLM-generated inputs for cases your logs do not cover yet

**LLM-as-a-judge**

- [ ] LLM-as-a-judge: a model grades another model's output against a written rubric, often with a short critique before the score
- [ ] Pairwise vs pointwise judging: picking the better of two answers vs scoring one answer on its own; pairwise is often more stable, pointwise is easier to track over time
- [ ] Judge biases: preferring the first answer shown (position bias), longer answers (verbosity bias), or its own model's answers (self-preference)
- [ ] Judge calibration: comparing the judge with your own labels on the same items, reading the disagreements, and refining the rubric on a calibration split only; assess agreement on a separate frozen split
- [ ] Judge agreement with humans (Cohen's kappa): an agreement score that corrects for agreeing by chance; raw percent agreement can look high when most answers pass

**RAG evals**

- [ ] RAGAS: an open-source library with RAG metrics such as faithfulness, response relevancy, context precision, and context recall
- [ ] Recall@k (fraction of relevant IDs retrieved) and MRR (reciprocal rank of first relevant result); report only for answerable items.
- [ ] Citation validity vs citation support: an existing source ID is not proof the source entails a claim.
- [ ] Retrieval vs generation failures: checking whether the right passages were found before blaming the model for a bad answer

**Observability and CI**

- [ ] Observability (Langfuse, Phoenix, Helicone): logging metadata and redacted opt-in traces with access controls, cost, and latency, and attaching scores to it
- [ ] Regression evals in CI: running the golden set on every commit and failing the build when a score drops below a set threshold

## Resources

- **[Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/)** — docs · ~45m · A case study of a real estate assistant that explains why evals drive improvement and lays out three levels: unit-test-style assertions run on every code change, human and LLM review of logged traces, and A/B tests; it also covers synthetic test inputs and tracking how well an LLM grader agrees with humans.
- **[Define success criteria and build evaluations (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)** — docs · ~1h · How to write specific, measurable success criteria, then design test cases that mirror real usage and include edge cases, with worked examples graded by exact match, cosine similarity, ROUGE-L, and an LLM using Likert, binary, or ordinal scales.
- **[Evaluating the Effectiveness of LLM-Evaluators (Eugene Yan)](https://eugeneyan.com/writing/llm-evaluators/)** — docs · ~2h · A long survey of LLM-as-a-judge research: direct scoring vs pairwise comparison, metrics for checking a judge against human labels (including Cohen's kappa), prompting and aligning judges, and the main criticisms; for the paper that popularized the method and measured position and verbosity bias, read [Zheng et al. 2023](https://arxiv.org/abs/2306.05685).
- **[List of available metrics (Ragas)](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/)** — docs · ~1h · The index of Ragas metrics, from the core RAG ones (context precision, context recall, faithfulness, response relevancy, noise sensitivity) to agent and general-purpose metrics, each linking to a page on what it measures and how it is scored; most metrics call an LLM, so running them uses your API key.
- **[Evaluation of LLM Applications (Langfuse)](https://langfuse.com/docs/evaluation/overview)** — docs · ~2h · An overview of evals in Langfuse, an open-source observability platform with a free cloud tier: datasets, experiments, LLM-as-a-judge scoring of live traces, checking a judge against human labels, and running experiments in CI. For an open-source alternative you can run locally, see [Arize Phoenix](https://arize.com/docs/phoenix).

## Mini-project

**Evaluate the shared Docs Q&A.** Use the versioned [50-item synthetic benchmark](../capstone/README.md) (20 development, 30 frozen test). Each has expected evidence IDs or an explicit no-answer label. Report retrieval metrics for answerable items, abstention accuracy for unanswerable items, and answer/citation support separately. The fixture is a learning lab, not an estimate of real-world accuracy. Add your own representative consented examples later, keeping paraphrases/related questions together in the same split.

For a real LLM judge, label the development outputs with a written rubric, calibrate on those 20 only, then freeze rubric, prompt and judge model. Independently label the 30 held-out outputs without seeing judge labels; evaluate agreement with Cohen's kappa and confusion matrix on those only. Do not revise prompts or rerankers based on test outcomes; version a new holdout if you need another development cycle.

**Done when:**

- [ ] A benchmark command emits a versioned report containing corpus/split SHA, configuration, Recall@k, MRR, abstention and citation validity/support, counts and p95 latency.
- [ ] A report contains the held-out judge/human confusion matrix, raw agreement and kappa (or explains why kappa is undefined). No overlap between calibration and judge test cases.
- [ ] The same fixtures compare the baseline and proposed configuration; record negative results too.
- [ ] A deterministic regression gate on a small offline smoke set fails on a known broken citation/abstention or retrieval implementation. CI does not require paid calls. Real-model evaluation can run manually/pre-release with budget limits.
- [ ] No raw real-user text is logged or reused without authorization.

## Next

Continue to [Layer 4: Agents](../04-agents/README.md).
