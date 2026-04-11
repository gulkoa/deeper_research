## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-24 - O(N^2) String Concatenation in Loops
**Learning:** String concatenation using `+=` inside loops creates O(N^2) time complexity because Python strings are immutable, forcing memory reallocation on every iteration. This is particularly harmful when formatting large datasets like scraped web page contents or aggregated API responses.
**Action:** Use list-based accumulation (`parts = []`, `parts.append()`) followed by `"".join(parts)` to ensure O(N) performance for large string construction.
