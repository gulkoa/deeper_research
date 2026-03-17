## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Python String Concatenation O(N^2) Anti-Pattern
**Learning:** Found an extensive use of the `O(N^2)` string concatenation (`+=`) in tight loops for formatting search results and streaming tokens in `app.py`, `utils.py`, and `multi_agent.py`. In Python, strings are immutable, and `+=` inside loops allocates new memory each iteration, resulting in significantly slower runtime and increased memory usage compared to list-based chunk building.
**Action:** Consistently replaced string concatenations in loops with a chunk list pattern `chunks = [] ... chunks.append(new_string) ... "".join(chunks)`. This scales cleanly with `O(N)` performance. Always prefer list building for accumulation strings.
