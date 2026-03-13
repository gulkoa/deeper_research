## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - String Concatenation O(N^2) Overhead
**Learning:** Using `+=` for string concatenation inside loops (such as token streaming or accumulating search sources) creates severe O(N^2) memory reallocation overhead. Testing showed ~3.6x speedups by using list-based construction (`"".join(list)`) when dealing with large string processing.
**Action:** Always prefer appending strings to a list and using `"".join()` at the end, rather than `+=` string concatenation inside loops.
