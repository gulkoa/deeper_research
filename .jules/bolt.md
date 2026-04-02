## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-05-15 - Replace O(N²) string concatenation with O(N) list joins
**Learning:** Using `+=` for string concatenation inside loops (like formatting search results or accumulating streaming tokens) causes O(N²) overhead because strings are immutable and reallocated every iteration.
**Action:** Always use list-based string construction (e.g., `parts = []`, `parts.append(str)`, `"".join(parts)`) when building large strings incrementally.
