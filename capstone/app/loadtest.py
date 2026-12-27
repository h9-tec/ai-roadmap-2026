"""Local-only HTTP smoke/load experiment, no external services."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from time import perf_counter
import httpx
from .benchmark import percentile


def run(n, workers, port):
    base = f"http://127.0.0.1:{port}"
    def one(_):
        start=perf_counter()
        try:
            r=client.post(base+"/ask",json={"question":"Which API authentication header carries the API key?"})
            success=r.status_code==200 and "auth" in r.json().get("citations",[])
        except (httpx.HTTPError,ValueError):
            success=False
        return (perf_counter()-start)*1000,success
    begin=perf_counter()
    with httpx.Client(timeout=10, trust_env=False) as client:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results=list(pool.map(one,range(n)))
    duration=perf_counter()-begin
    times=[t for t,_ in results]
    return {"target":base+"/ask","n":n,"concurrency":workers,"p50_ms":percentile(times,.5),"p95_ms":percentile(times,.95),"p99_ms":percentile(times,.99),
            "throughput_requests_s":n/duration,"failure_rate":sum(not ok for _,ok in results)/n,"cost":None,
            "scope":"offline extractive mock API; includes HTTP transport and response parsing, not actual LLM serving latency"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--n",type=int,default=50,choices=range(1,501))
    p.add_argument("--concurrency",type=int,default=4,choices=range(1,33))
    p.add_argument("--port",type=int,default=8000)
    a=p.parse_args()
    print(json.dumps(run(a.n,a.concurrency,a.port),indent=2))
if __name__=="__main__":main()
