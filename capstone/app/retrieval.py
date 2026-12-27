"""Small inspectable retrieval implementations, not production-grade search."""
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
STOP = set("a an the is are of to for in on with what which how does do can i my you it be when by please tell me".split())


def tokens(text: str) -> list[str]:
    return [w for w in re.findall(r"[^\W_]+", text.lower()) if w not in STOP]


def load_docs() -> list[dict]:
    return json.loads((DATA_DIR / "docs.json").read_text())


def bm25(query: str, docs: list[dict], k1=1.5, b=0.75) -> dict[str, float]:
    terms = set(tokens(query))
    counts = [Counter(tokens(d["title"] + " " + d["text"])) for d in docs]
    avgdl = sum(map(lambda c: sum(c.values()), counts)) / max(1, len(docs))
    df = {t: sum(t in c for c in counts) for t in terms}
    result = {}
    for d, c in zip(docs, counts):
        score = 0.0
        for t in terms:
            tf = c[t]
            if tf:
                inv = math.log(1 + (len(docs) - df[t] + .5) / (df[t] + .5))
                score += inv * tf * (k1 + 1) / (tf + k1 * (1 - b + b * sum(c.values()) / max(avgdl, 1)))
        result[d["id"]] = score
    return result


def char_vector(text: str, dims=512) -> list[float]:
    """A hashed character n-gram lexical proxy, NOT a learned embedding."""
    v = [0.0] * dims
    for word in tokens(text):
        padded = f"^{word}$"
        for i in range(len(padded) - 2):
            h = hashlib.sha256(padded[i:i+3].encode()).digest()
            v[int.from_bytes(h[:4], "big") % dims] += 1
    norm = math.sqrt(sum(x*x for x in v))
    return [x / norm if norm else 0.0 for x in v]


def vector_scores(query: str, docs: list[dict]) -> dict[str, float]:
    q = char_vector(query)
    return {d["id"]: sum(a*b for a, b in zip(q, char_vector(d["title"] + " " + d["text"]))) for d in docs}


def ranked(scores: dict[str, float]) -> list[str]:
    return sorted((k for k, v in scores.items() if v > 0), key=lambda k: (-scores[k], k))


def rrf(*lists: list[str], constant=60) -> dict[str, float]:
    out: dict[str, float] = {}
    for row in lists:
        for rank, identifier in enumerate(row, 1):
            out[identifier] = out.get(identifier, 0.0) + 1 / (constant + rank)
    return out


def retrieve(query: str, docs: list[dict], method="bm25", k=3) -> list[dict]:
    if not 1 <= k <= 10:
        raise ValueError("k must be in [1,10]")
    if method == "bm25":
        scores = bm25(query, docs)
    elif method == "char_proxy":
        scores = vector_scores(query, docs)
    elif method in {"hybrid", "hybrid_rerank"}:
        scores = rrf(ranked(bm25(query, docs)), ranked(vector_scores(query, docs)))
    else:
        raise ValueError("unknown retrieval method")
    ids = ranked(scores)
    by_id = {d["id"]: d for d in docs}
    if method == "hybrid_rerank":
        # Transparent lexical reranker for learning; replace with a real cross-encoder.
        q = set(tokens(query))
        ids = ids[:max(k, 8)]
        ids.sort(key=lambda i: (-len(q & set(tokens(by_id[i]["title"]+" "+by_id[i]["text"]))) / max(1, len(q)), -scores[i], i))
    return [{"id": i, "score": scores[i], "text": by_id[i]["text"], "title": by_id[i]["title"]} for i in ids[:k]]


def grounded_answer(query: str, hits: list[dict]) -> dict:
    """Extractive mock, not an LLM. Reject insufficient lexical evidence."""
    q = set(tokens(query))
    if not hits or not q:
        return {"answer": "I don't know.", "citations": [], "abstained": True}
    # This intentionally modest baseline has failure cases; do not tune on test.
    best = hits[0]
    overlap = q & set(tokens(best["title"] + " " + best["text"]))
    if len(overlap) < 2 or len(overlap)/len(q) < .45:
        return {"answer": "I don't know.", "citations": [], "abstained": True}
    return {"answer": best["text"], "citations": [best["id"]], "abstained": False}
