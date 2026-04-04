import time
import asyncio
from langchain.chat_models import init_chat_model
from pydantic import BaseModel

class Summary(BaseModel):
    summary: str
    key_excerpts: list[str]

def test_init_overhead():
    start = time.perf_counter()
    for _ in range(100):
        model = init_chat_model(
            model="gpt-4o-mini",
            api_key="fake",
            tags=["langsmith:nostream"]
        ).with_structured_output(Summary).with_retry(
            stop_after_attempt=2
        )
    end = time.perf_counter()
    print(f"Time without cache: {(end - start)*1000/100:.2f}ms per call")

import functools

@functools.lru_cache(maxsize=128)
def get_cached_model(model_name, api_key):
    return init_chat_model(
        model=model_name,
        api_key=api_key,
        tags=["langsmith:nostream"]
    ).with_structured_output(Summary).with_retry(
        stop_after_attempt=2
    )

def test_init_cached():
    start = time.perf_counter()
    for _ in range(100):
        model = get_cached_model("gpt-4o-mini", "fake")
    end = time.perf_counter()
    print(f"Time with cache: {(end - start)*1000/100:.2f}ms per call")

if __name__ == "__main__":
    test_init_overhead()
    test_init_cached()