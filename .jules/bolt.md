## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-05-24 - LangChain Chat Model Initialization Overhead
**Learning:** Initializing chat models repeatedly in tight loops (e.g. `init_chat_model` inside `tavily_search` for every invocation) introduces significant overhead (~26ms per call). When aggregating many search queries or working with multiple agents, this compounds to seconds of wasted latency per workflow.
**Action:** Extract model initialization into a globally scoped helper function and decorate it with `@functools.lru_cache`. Ensure any dictionary configurations (like `extra_kwargs`) are converted to hashable types (e.g. tuples of tuples) before passing them to the cached helper.
