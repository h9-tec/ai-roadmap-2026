"""Report fixed-split metrics, denominators and timing; no network calls."""
import argparse
import hashlib
import json
import math
from time import perf_counter
from .retrieval import DATA_DIR, load_docs, retrieve, grounded_answer

METHODS = ("bm25", "char_proxy", "hybrid", "hybrid_rerank")


def percentile(values, q):
    return sorted(values)[max(0, math.ceil(q*len(values))-1)] if values else None


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def score_answer(item, hits, ans):
    gold = set(item["relevant_ids"])
    ids = {h["id"] for h in hits}
    cites = set(ans["citations"])
    fragment = (item["answerable"] and not ans["abstained"] and
                item["expected_support"].casefold() in ans["answer"].casefold())
    return {"fragment_match": bool(fragment),
            "citation_valid": bool(cites) and cites.issubset(ids) and not ans["abstained"],
            "evidence_support": bool(fragment and cites and cites.issubset(gold & ids))}


def evaluate(method, split, *, k=3, retriever=retrieve, answerer=grounded_answer):
    docs = load_docs()
    items = [i for i in json.loads((DATA_DIR/"benchmark.json").read_text()) if i["split"] == split]
    recall, rr, abstain_correct, supported, valid, elapsed, latencies = [], [], [], [], [], [], []
    fragments = []
    cases = []
    for item in items:
        start = perf_counter()
        hits = retriever(item["question"], docs, method, k)
        elapsed.append((perf_counter()-start)*1000)
        ans = answerer(item["question"], hits)
        latencies.append((perf_counter()-start)*1000)
        ids = [h["id"] for h in hits]
        gold = set(item["relevant_ids"])
        if gold:
            recall.append(len(gold & set(ids))/len(gold))
            rr.append(next((1/r for r,i in enumerate(ids,1) if i in gold),0))
        abstain_correct.append(ans["abstained"] == (not item["answerable"]))
        grade = score_answer(item, hits, ans)
        if not ans["abstained"]:
            valid.append(grade["citation_valid"])
        # This is an exact evidence-fragment diagnostic only, not semantic entailment.
        if item["answerable"]:
            fragments.append(grade["fragment_match"])
            supported.append(grade["evidence_support"])
        cases.append({"id":item["id"],"retrieved":ids,"citations":ans["citations"],"abstained":ans["abstained"]})
    def metric(xs):
        return {"value":round(sum(xs)/len(xs),6) if xs else None,"n":len(xs)}
    unans = [i["abstained"] for i,item in zip(cases,items) if not item["answerable"]]
    return {"method":method,"split":split,"k":k,"n":len(items),
            "corpus_sha256":digest(DATA_DIR/"docs.json"),"benchmark_sha256":digest(DATA_DIR/"benchmark.json"),
            "recall_at_k":metric(recall),"mrr_at_k":metric(rr),
            "abstention_decision_accuracy":metric(abstain_correct),"unanswerable_abstention":metric(unans),
            "citation_id_validity_nonabstained":metric(valid),"answer_fragment_match_answerable":metric(fragments),"exact_evidence_support_answerable":metric(supported),
            "retrieval_p95_ms":round(percentile(elapsed,.95),3),
            "total_p95_ms":round(percentile(latencies,.95),3),"cost":None,
            "note":"Synthetic lab; char_proxy and reranker are lexical proxies, not neural models. Offline extractive answers; evidence fragment is not semantic correctness or judge accuracy.","cases":cases}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev","test"],default="dev")
    parser.add_argument("--method",choices=[*METHODS,"all"],default="all")
    parser.add_argument("--k",type=int,default=3,choices=range(1,11))
    parser.add_argument("--output")
    args=parser.parse_args()
    methods=METHODS if args.method=="all" else [args.method]
    data=[evaluate(m,args.split,k=args.k) for m in methods]
    out=json.dumps(data,indent=2)
    if args.output:
        from pathlib import Path
        Path(args.output).write_text(out+"\n")
    print(out)


if __name__=="__main__":
    main()
