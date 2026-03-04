## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-05-15 - Token Streaming String Concatenation Bottleneck
**Learning:** Using `+=` for string concatenation within an asynchronous token streaming loop (like LangGraph's `astream_events`) degrades to O(N²) time complexity. While CPython occasionally optimizes single-reference string concatenations, this optimization frequently fails in complex asynchronous event loops, resulting in thousands of intermediate string allocations when generating large reports.
**Action:** Always accumulate streamed tokens in a list (e.g., `chunks.append(token)`) and use `"".join(chunks)` at the end of the stream, or rely on framework-provided buffer aggregators.
