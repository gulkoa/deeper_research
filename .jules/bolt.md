## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Python String Concatenation Bottleneck
**Learning:** Using `+=` string concatenation inside asynchronous streaming loops (e.g., token streaming `on_chat_model_stream` via `astream_events`) creates an O(N^2) overhead because Python strings are immutable and each addition requires reallocating the memory.
**Action:** Always use a list to accumulate string chunks (`chunks.append(str)`) and combine them via `"".join(chunks)` at the end, yielding O(N) execution time.
