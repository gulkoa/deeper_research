## 2024-05-24 - SHA256 Deduplication Overhead
**Learning:** Using `hashlib.sha256` for in-memory string deduplication is significantly slower (approx 2x slower) than using Python's native `set` with string content directly.
**Action:** Always prefer `set()` for string deduplication unless cryptographic hashing is strictly required.
## 2024-05-24 - Repository Hygiene during Async Iteration
**Learning:** Leaving temporary sandbox scripts (e.g., `test_scrape.py`, output diff texts) causes code reviews to fail entirely due to workspace pollution, even if the primary code changes are safe and performant.
**Action:** Always verify with `git status` or explicitly remove all `tmp_*`, `test_*`, and scratchpad files before submitting a PR or triggering a code review step.
