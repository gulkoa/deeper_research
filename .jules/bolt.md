## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Async Concurrency and String Building
**Learning:** In async contexts, sequentially awaiting network calls (like HTTP fetching in a loop) creates O(N) latency bottlenecks. Replacing these with `asyncio.gather` turns it into O(1) concurrent latency, yielding ~10x speedup for 10 items. Furthermore, doing string concatenation `+=` in an async loop often defeats CPython's fast-path optimization and leads to O(N^2) degradation; always use `[].append()` and `"".join()` for building strings in async functions.
**Action:** Identify loops that execute independent `await` statements (especially network/I/O) and refactor them to use `asyncio.gather`. Always prefer list-based string building in async functions.
