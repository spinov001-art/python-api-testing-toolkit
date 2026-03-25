"""Python API Testing Toolkit — test any endpoint quickly."""
import requests, time, sys, json
from concurrent.futures import ThreadPoolExecutor

class APITester:
    def test(self, url, method="GET", headers=None, json_data=None, timeout=10):
        start = time.time()
        try:
            resp = requests.request(method, url, headers=headers, json=json_data, timeout=timeout)
            latency = time.time() - start
            return {
                "url": url, "status": resp.status_code,
                "latency": f"{latency:.3f}s", "size": f"{len(resp.content)/1024:.1f}KB",
                "content_type": resp.headers.get("content-type", "unknown")
            }
        except Exception as e:
            return {"url": url, "error": str(e)}

    def stress_test(self, url, requests_count=50, concurrency=5):
        results = []
        with ThreadPoolExecutor(max_workers=concurrency) as ex:
            futures = [ex.submit(self.test, url) for _ in range(requests_count)]
            results = [f.result() for f in futures]
        
        latencies = [float(r["latency"].rstrip("s")) for r in results if "latency" in r]
        errors = [r for r in results if "error" in r]
        return {
            "total": requests_count, "errors": len(errors),
            "avg_latency": f"{sum(latencies)/len(latencies):.3f}s" if latencies else "N/A",
            "error_rate": f"{len(errors)/requests_count*100:.1f}%"
        }

APIS = {
    "github": "https://api.github.com",
    "httpbin": "https://httpbin.org/get",
    "openalex": "https://api.openalex.org/works?search=test&per_page=1",
    "dblp": "https://dblp.org/search/publ/api?q=test&format=json&h=1",
    "crtsh": "https://crt.sh/?q=example.com&output=json",
}

if __name__ == "__main__":
    tester = APITester()
    target = sys.argv[1] if len(sys.argv) > 1 else "all"
    
    if target.startswith("http"):
        print(json.dumps(tester.test(target), indent=2))
    else:
        apis = APIS if target == "all" else {target: APIS.get(target, target)}
        for name, url in apis.items():
            result = tester.test(url)
            status = result.get("status", "ERR")
            latency = result.get("latency", "N/A")
            print(f"{'✅' if status == 200 else '❌'} {name:12s} | {status} | {latency} | {url[:50]}")
