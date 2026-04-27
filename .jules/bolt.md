## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2024-05-24 - LangChain ChatModel caching
**Learning:** LangChain `ChatModel`s and their wrapped `.with_structured_output()` and `.with_retry()` variants (which return `Runnable`s) are stateless and thread/async-safe, making them safe to share globally via module-level `@functools.lru_cache`. Doing so eliminates significant instantiation overhead (e.g., Pydantic schema parsing in structured outputs) during repetitive tool executions.
**Action:** Use `@functools.lru_cache` on a factory function to cache chat model instantiation when models are initialized repeatedly within loops or frequent tool calls.
