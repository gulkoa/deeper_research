## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - O(N^2) String Concatenation Bottleneck
**Learning:** Using `+=` for string concatenation inside loops (like building large final reports or compiling extensive search results) creates an O(N^2) performance bottleneck due to strings being immutable in Python, requiring a new string to be allocated and copied every time.
**Action:** Always use a list to accumulate string chunks (e.g., `text_list.append(chunk)`) and then construct the final string with `"".join(text_list)`. This reduces the time complexity to O(N).
