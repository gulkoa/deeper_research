## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Async String Concatenation O(N^2) Degradation
**Learning:** CPython's string concatenation `+=` optimization (in-place realloc when refcount is 1) is defeated in asynchronous functions where the event loop runs or intermediate string references exist. This causes severe O(N^2) performance degradation (e.g., 377x slower on large strings) when concatenating search results in an async loop.
**Action:** Always use list accumulation and `"".join(parts)` for constructing large strings, especially in asynchronous contexts or loops.
