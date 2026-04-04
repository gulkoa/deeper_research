## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2026-04-04 - Caching LangChain Chat Models
**Learning:** Initializing chat models with chains attached (e.g., `init_chat_model(...).with_structured_output(...).with_retry(...)`) incurs non-trivial overhead (~26ms). Since LangChain models/runnables are stateless and thread/async-safe, this initialization can be cached globally using `functools.lru_cache`, bringing subsequent call overhead down to <1µs. When caching with dictionary arguments (like `extra_kwargs`), they must be serialized (e.g., `json.dumps(dict, sort_keys=True)`) to be hashable.
**Action:** Use module-level `functools.lru_cache` for repeated LangChain model initializations across tools or loops to avoid instantiation latency.