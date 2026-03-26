## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Python String Formatting Performance (+= vs "".join)
**Learning:** Using `+=` for string concatenation in Python loops (especially for large strings like search results or streaming outputs) results in $O(N^2)$ time complexity due to memory reallocation. Converting to a list and using `"".join()` provides $O(N)$ performance, yielding significant speedups for large inputs.
**Action:** Always prefer `"".join(list_of_strings)` over `string += new_string` when accumulating strings in loops.

## 2024-05-25 - Langchain ChatModel Initialization Overhead
**Learning:** Calling `init_chat_model()` and `.with_structured_output()` within tight loops or frequently called tool functions introduces ~26ms of overhead per call. Langchain ChatModels and their wrapped runnables are stateless and thread-safe.
**Action:** Extract model initialization into a separate helper function and use `@functools.lru_cache` to cache the initialized model instance. Ensure all arguments to the cached function are hashable (e.g., convert `dict` to `tuple`).
