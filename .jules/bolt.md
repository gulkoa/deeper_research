## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-03-18 - Chat Model Initialization Overhead
**Learning:** Re-initializing a chat model with `.with_structured_output(...)` repeatedly within a tool call inside a loop has a non-negligible cost (due to Pydantic parsing and schema generation overhead). It takes roughly ~10ms per instantiation, adding up quickly for multiple search iterations or parallel tool calls.
**Action:** Use `@functools.lru_cache` to cache model instantiation (and schema generation) when the initialization arguments remain the same across tool calls.
