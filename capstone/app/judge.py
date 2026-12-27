"""Agreement helper for binary human / model-judge labels.

Use on independently labeled, frozen test outputs after calibration on dev.
"""
from collections import Counter


def agreement(human: list[int], judge: list[int]) -> dict:
    if len(human) != len(judge) or not human or any(x not in {0, 1} for x in human + judge):
        raise ValueError("provide equally sized nonempty binary label lists")
    n = len(human)
    pairs = Counter(zip(human, judge))
    observed = sum(h == j for h,j in zip(human, judge))/n
    p1, p2 = sum(human)/n, sum(judge)/n
    expected = p1*p2 + (1-p1)*(1-p2)
    return {"n": n, "agreement": observed, "kappa": (observed-expected)/(1-expected) if expected != 1 else None,
            "confusion_human_rows_judge_columns": [[pairs[(0,0)],pairs[(0,1)]],[pairs[(1,0)],pairs[(1,1)]]]}
