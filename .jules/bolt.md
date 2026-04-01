## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2025-10-24 - LLM Initialization Overhead
**Learning:** `init_chat_model` has a measurable initialization overhead per call (~26ms). In loops or highly concurrent contexts (like parallel web search summarization), this adds up. Re-initializing identical models across different search result iterations slows down processing significantly.
**Action:** Extract LLM initialization to a globally-scoped helper function decorated with `@functools.lru_cache` and convert unhashable parameters like dicts to tuple of tuples. This reduces initialization time on subsequent calls to <1µs.
