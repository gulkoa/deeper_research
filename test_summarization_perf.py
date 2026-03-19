import asyncio
from langchain_core.runnables import RunnableConfig
from open_deep_research.utils import tavily_search, _get_summarization_model
import functools
import time

def run():
    # Warm up lru_cache
    _get_summarization_model("openai:gpt-4o-mini", 8192, "fake_key", 3)
    t0 = time.time()
    for _ in range(100):
        _get_summarization_model("openai:gpt-4o-mini", 8192, "fake_key", 3)
    t1 = time.time()
    print(f"Cached calls: {(t1-t0)*1000:.2f}ms")

if __name__ == "__main__":
    run()
