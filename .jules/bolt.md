## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2024-04-09 - O(N^2) String Concatenation Anti-Pattern
**Learning:** Using `+=` for string concatenation in loops (especially over network streams or large token sets) causes O(N^2) memory reallocation overhead in Python, which becomes a severe bottleneck for large generations.
**Action:** Always use a list to accumulate string chunks and call `"".join(chunks)` at the end for O(N) performance.
