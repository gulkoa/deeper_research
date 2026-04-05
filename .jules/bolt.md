## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-01-22 - Python String Concatenation O(n^2) Overhead
**Learning:** Across the codebase (specifically in search result formatters and chunk streaming), repeated `+=` string concatenation was used. Because strings in Python are immutable, `+=` forces Python to allocate a new string and copy the contents of both operands into it. In a loop, this leads to an O(n^2) overhead, severely impacting performance for large aggregated texts like HTML scraping or combined summaries.
**Action:** Always use the list builder pattern: `parts = []`, `parts.append(chunk)`, `"".join(parts)` for aggregating strings in loops.
