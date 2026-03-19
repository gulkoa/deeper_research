import time
import asyncio
import functools
from langchain.chat_models import init_chat_model
from open_deep_research.state import Summary

@functools.lru_cache()
def init_model_cached(model_name, max_tokens, api_key, max_retries):
    return init_chat_model(
        model=model_name,
        max_tokens=max_tokens,
        api_key=api_key,
        tags=["langsmith:nostream"]
    ).with_structured_output(Summary).with_retry(
        stop_after_attempt=max_retries
    )

init_model_cached("openai:gpt-4o-mini", 8192, "fake_key", 3)
t0 = time.time()
for _ in range(100):
    init_model_cached("openai:gpt-4o-mini", 8192, "fake_key", 3)
t1 = time.time()
print(f"100 cached model inits took: {(t1-t0)*1000:.2f}ms")
