## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-24 - `init_chat_model` Initialization Overhead
**Learning:** Initializing chat models with `init_chat_model` (along with `.with_structured_output()` and `.with_retry()`) takes about ~26ms per call. When done repeatedly within tool execution (like formatting many search results), this overhead accumulates into significant latency.
**Action:** Wrap model initialization inside a top-level `@functools.lru_cache` helper to ensure the initialization and schema generation overhead is only paid once per unique configuration, reducing subsequent model fetches to <1µs. Note: Always convert dicts to tuples of tuples before caching to avoid `TypeError: unhashable type: 'dict'`.
