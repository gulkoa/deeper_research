## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2026-04-08 - String Construction Overhead
**Learning:** Using `+=` string concatenation inside loops (like building `final_report_text` chunk by chunk, or aggregating `source_str` and HTML contents) causes O(N²) memory reallocation and copying. In deep research agents where text blobs can easily exceed 10KB-100KB, this creates a severe CPU bottleneck and drastically slows down streaming or result formatting.
**Action:** Always use list-based string building (`[].append()` followed by `"".join())` for aggregating large strings or streaming tokens to guarantee O(N) performance.
