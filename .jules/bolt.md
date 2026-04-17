## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2024-05-24 - Python String Concatenation O(N^2)
**Learning:** Python string concatenation (`+=`) in tight loops or over massive payloads (like raw web pages or AI context arrays) frequently causes O(N^2) performance degradation due to memory reallocation. CPython fast path is often defeated when intermediate string references exist or are passed around.
**Action:** Always prefer the list builder pattern (`[].append()` followed by `"".join()`) when constructing large strings iteratively, especially for agentic workflows generating large contextual prompts.
