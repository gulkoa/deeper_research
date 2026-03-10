## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Inefficient String Concatenation Pattern
**Learning:** String concatenation using `+=` inside large loops (e.g. streaming LLM chunks or building large output strings) can lead to O(N^2) overhead as Python creates new strings on each loop iteration.
**Action:** When accumulating output parts or streaming tokens, always use an array with `.append()` inside the loop and `"".join()` at the end, which is O(N) and much faster for long concatenations.