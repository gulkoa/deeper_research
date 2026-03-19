## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.


## 2024-05-25 - init_chat_model Overhead
**Learning:** `init_chat_model` from `langchain.chat_models` takes roughly ~25ms per call. When repeatedly invoked in loops or per-search query (e.g. `tavily_search` summarization logic), this adds significant latency.
**Action:** Use `@functools.lru_cache` to cache model initialization when the configuration (model name, tokens, api key) remains constant across invocations. When arguments are unhashable dictionaries (like `extra_kwargs`), convert them to `tuple(dict.items())` before passing to the cached helper.
