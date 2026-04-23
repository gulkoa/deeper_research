## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-18 - [Python O(N^2) String Concatenation Pattern]
**Learning:** Python's CPython string concatenation (`+=`) fast-path optimization is easily defeated in asynchronous loops that yield back to the event loop, or when strings have other references. Building large text strings piece-by-piece via `+=` in large scraping/search processing scripts degrades performance into O(N^2).
**Action:** Always use the list-based approach (`parts = []`, `parts.append(val)`, `"".join(parts)`) to construct large text strings within iterations or stream processors in async applications.
