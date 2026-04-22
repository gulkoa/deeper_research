## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-05-25 - ChatModel Initialization Overhead
**Learning:** LangChain's `init_chat_model` (along with its `.with_structured_output()` and `.with_retry()` wrappers) incurs approximately ~0.3s of instantiation overhead per call. In repetitive loops or frequent tool executions (like `tavily_search` summarizations), this adds up significantly.
**Action:** When initializing chat models that are used repeatedly with the same configuration, cache the resulting Runnable object globally at the module level using `@functools.lru_cache()`. When caching functions with dictionary arguments (like `extra_kwargs`), serialize the dict to a string using `json.dumps(dict, sort_keys=True)` to make it hashable for `lru_cache`.
