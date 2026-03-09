## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-05-15 - [Avoid String Concatenation in Async Event Loops]
**Learning:** Large string concatenations in Python using `+=` inside loops operate in O(N^2) time, leading to significant overhead and blocked threads in asynchronous applications. This is especially prevalent when aggregating text streams or formatting large search outputs.
**Action:** Use list-based string building by appending chunks to a list and joining them at the end with `"".join(list)`. This reduces the complexity to O(N) and prevents UI hangs.
