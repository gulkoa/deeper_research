## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2026-03-03 - Chat Model Initialization Overhead
**Learning:** The `init_chat_model` function in `langchain.chat_models` has a significant initialization overhead (approx 26ms per call). When called repeatedly in loops or concurrent tasks (e.g., during search result summarization), it causes a measurable performance bottleneck. Using `functools.lru_cache` reduces subsequent initialization times to <1µs.
**Action:** Always cache the initialization of chat models when they are created dynamically with identical configurations inside a loop or async gather operation. When caching functions that accept dictionaries (like kwargs), convert them to hashable tuples (`tuple(dict.items())`) first.
