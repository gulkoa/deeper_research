## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-06-11 - Chat Model Initialization Overhead
**Learning:** `init_chat_model` combined with schema processing (`with_structured_output`) introduces an overhead of ~26ms per call. Repeated initializations in frequently called tools like `tavily_search` accumulate significantly.
**Action:** Use `@functools.lru_cache` to cache model initialization when arguments (model, max tokens, keys) are stable. This reduces the initialization overhead from ~26ms to <1µs.
