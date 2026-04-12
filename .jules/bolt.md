## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-11-21 - Parallelizing URL Fetching in legacy/utils.py
**Learning:** Sequential HTTP requests in `scrape_pages` caused significant I/O bottlenecks. Switching from a synchronous-style `for` loop to concurrent `asyncio.gather` for URL fetching reduces scraping time from ~6.5s to ~1.2s for 10 URLs with simulated 0.5s latency, a ~5.4x improvement.
**Action:** Always use `asyncio.gather` (or equivalent parallel execution mechanism) when performing multiple independent I/O-bound operations (like network requests) in async functions. Also prefer `"".join()` over `+=` for string concatenation inside loops to avoid O(N^2) overhead on large inputs.
