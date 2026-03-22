## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - init_chat_model Overhead
**Learning:** `init_chat_model()` and `with_structured_output()` are expensive (~26ms per call) because they parse the model and structured output schema on every invocation.
**Action:** Always cache model initialization using `@functools.lru_cache` for repeatedly invoked tools (e.g., search tools, tool wrappers) and ensure the cache is defined at the global scope so it's not recreated per call.
