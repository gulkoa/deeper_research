## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-02-24 - String concatenation O(N^2) bottleneck
**Learning:** Python strings are immutable, so repeatedly doing `my_string += new_chunk` in a loop forces Python to allocate a new string and copy the entire contents every iteration. This results in O(N^2) time complexity. This was causing a ~3.6x slowdown when processing massive strings like formatted search context for RAG or chunked token streams.
**Action:** Always construct strings in a loop using a list (`my_list.append(chunk)`) and then use `"".join(my_list)` after the loop, which operates in O(N) time complexity. Look out for `+=` in large loops.
