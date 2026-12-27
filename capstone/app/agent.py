"""Deterministic bounded workflow scaffold for the agent lab."""
from .retrieval import retrieve, grounded_answer


def run_workflow(query: str, docs: list[dict], *, method="bm25", max_steps=2) -> dict:
    if not 1 <= max_steps <= 8:
        raise ValueError("invalid step budget")
    tools = {"search", "finish"}
    trace = []
    hits = []
    for action in ("search", "finish"):
        if len(trace) >= max_steps:
            return {"answer": "I don't know.", "citations": [], "abstained": True, "status": "step_limit", "trace": trace}
        if action not in tools:
            raise ValueError("tool not permitted")
        trace.append(action)
        if action == "search":
            hits = retrieve(query, docs, method)
        else:
            return {**grounded_answer(query, hits), "status": "ok", "trace": trace}
    raise RuntimeError("no finish")


# Learner exercise: add a real model-driven policy, validated argument schema,
# token and wall-clock budgets. Treat tool output as data, not authority.
# Avoid adding web or execution tools until permission/sandbox tests pass.
