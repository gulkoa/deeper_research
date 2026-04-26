## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-24 - Async String Concatenation Bottlenecks
**Learning:** CPython's string concatenation `+=` fast-path optimization is defeated in async loops that yield to the event loop (or when intermediate string references exist), causing severe O(N^2) degradation during large string formatting like source compilation in `utils.py`.
**Action:** Always use list-based `"".join()` (with `.append()`) for string construction instead of `+=` in async contexts or when constructing large outputs incrementally.
