## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2024-04-10 - LLM Initialization and Schema Generation Overhead
**Learning:** Initializing LangChain `ChatModel`s and wrapping them with `.with_structured_output()` and `.with_retry()` has significant overhead due to Pydantic schema generation, especially inside tight loops or concurrent search operations (`tavily_search`). These wrapped models (`Runnable`s) are stateless and thread/async-safe, so they can be safely cached globally.
**Action:** Always use a global module-level `@functools.lru_cache` helper function to cache model initialization for structured output generation rather than recreating them per invocation. Ensure `import functools` is added when applying this optimization.
