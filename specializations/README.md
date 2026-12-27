# Optional specialization tracks

The core path is applied LLM engineering. It is not a substitute for foundational ML, statistics, research methodology or specialized engineering.

| Goal | Study and build |
|---|---|
| ML engineer / data scientist | Probability and statistics, calculus and linear algebra, preprocessing, supervised/unsupervised learning, feature engineering, leakage, model selection, metrics, reproducible ML pipelines. [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) and [scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html); compare baselines on a held-out dataset. |
| Model training / research | Implement attention in PyTorch, read [Attention Is All You Need](https://arxiv.org/abs/1706.03762), train a small language model, document data provenance, loss and ablations. [PyTorch tutorials](https://docs.pytorch.org/tutorials/). |
| Fine-tuning / model adaptation | SFT, LoRA/QLoRA, preference optimization, supervised and preference data quality, train/dev/test separation; [TRL](https://huggingface.co/docs/trl/index). Compare to frozen baseline and report regressions; hardware may cost money. |
| Systems / MLOps | Containerization, orchestration, data/model registries, inference serving, distributed systems and observability; practice deployment, incident diagnosis and rollback. |

Each track is optional and separate from the 25-week estimate. Pick based on a target role rather than trying to learn every framework.
