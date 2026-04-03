## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - Chat Model Initialization Overhead in Tools
**Learning:** Initializing chat models and defining structured output schemas dynamically within tool functions (like `tavily_search`) adds measurable overhead on every invocation because these components are re-created each time. LangChain models are stateless, making them safe to cache globally.
**Action:** Use `@functools.lru_cache` on module-level helper functions (`_get_summarization_model`) to cache initialized model and schema instances across tool calls, avoiding redundant O(N) initialization costs. When arguments include dictionaries (like `extra_kwargs`), serialize them to JSON strings to maintain cache key hashability.
