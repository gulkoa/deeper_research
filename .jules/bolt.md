## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-03-15 - O(N^2) String Concatenation Bottleneck
**Learning:** String concatenation (`+=`) in loops processing streams (`async for` token streams) and formatting large search results (e.g., in `app.py` and `utils.py`) scales quadratically in Python. This codebase frequently constructs massive source/report outputs which hit heavy performance degradation this way.
**Action:** Always use list accumulation and `"".join()` (`chunks.append()`) for any text formatting, streaming, or accumulation loop handling tokens or web-scraped contents.
