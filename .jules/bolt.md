## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - O(N^2) string concatenation overhead
**Learning:** Using the `+=` operator for string accumulation within large loops exhibits O(N^2) complexity because Python strings are immutable and each addition copies the string. This is particularly slow for accumulating asynchronous token streams (`final_report_text += content`) and formatting large search results.
**Action:** Always accumulate string parts in a list (e.g., `parts.append(content)`) and construct the final string once using `"".join(parts)` for O(N) linear time construction.
