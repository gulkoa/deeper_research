## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.

## 2025-02-17 - Aiohttp and Requests Session Connection Pooling
**Learning:** In asynchronous applications heavily relying on fetching external web resources concurrently, instantiating `aiohttp.ClientSession` or `requests.Session` per task or URL drastically degrades performance due to repeated TCP/TLS handshakes and DNS lookups.
**Action:** When working on asynchronous loops or concurrency constructs (like `asyncio.gather`), define the session context (`async with aiohttp.ClientSession() as session`) at the highest level possible and pass the shared session reference down into the individual task coroutines. This reuses connections and optimizes network performance substantially.
