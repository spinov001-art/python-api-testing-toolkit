# Python API Testing Toolkit 🧪

> Test any API endpoint in seconds. Built-in support for auth, rate limits, and response validation.

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Quick Start

```bash
pip install requests
python api_tester.py
```

## What It Does

```python
from api_tester import APITester

tester = APITester()

# Test any API
result = tester.test("https://api.github.com/users/torvalds")
print(result)
# {status: 200, latency: 0.15s, size: 1.2KB, headers: {...}}

# Test with auth
result = tester.test("https://api.example.com/data",
    headers={"Authorization": "Bearer token"})

# Test POST
result = tester.test("https://httpbin.org/post",
    method="POST", json={"key": "value"})

# Rate limit testing
results = tester.stress_test("https://api.example.com", requests=100, concurrency=10)
print(f"Avg latency: {results['avg_latency']}ms")
print(f"Error rate: {results['error_rate']}%")
```

## Built-in API Tests

Pre-configured tests for popular free APIs:

```bash
python api_tester.py --test github    # GitHub API
python api_tester.py --test httpbin   # httpbin.org
python api_tester.py --test fred      # FRED Economic API
python api_tester.py --test nvd       # NVD Vulnerability API
python api_tester.py --test openalex  # OpenAlex Research API
python api_tester.py --test all       # Test all
```

## Use Cases

- API health monitoring
- Performance benchmarking
- Rate limit discovery
- Response format validation
- Pre-integration testing

## Related

- [Awesome Free APIs 2026](https://github.com/spinov001-art/awesome-free-apis-2026) — 500+ APIs to test
- [Python API Wrapper Template](https://github.com/spinov001-art/python-api-wrapper-template) — Build wrappers
- [FRED Economic Data](https://github.com/spinov001-art/fred-economic-data) — Economic API tool
- [NVD Vulnerability Scanner](https://github.com/spinov001-art/nvd-vulnerability-scanner) — Security API tool

## License

MIT
