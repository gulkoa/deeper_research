## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2025-05-25 - LLM Setup Caching
**Learning:** Instantiating LangChain chat models and chaining wrappers (e.g., `.with_structured_output`, `.with_retry`) has measurable overhead (~0.3s per instantiation). However, these objects are stateless and thread-safe.
**Action:** Use `@functools.lru_cache` on a top-level helper function to memoize and reuse LangChain model configurations in recurring task loops (like tool calls) to save CPU time.
