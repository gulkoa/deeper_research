import asyncio
import time
import httpx
import pytest
from unittest.mock import patch

from legacy.utils import scrape_pages

@pytest.mark.asyncio
async def test_scrape_pages_parallel():
    urls = ["https://example.com/1", "https://example.com/2", "https://example.com/3"]
    titles = ["1", "2", "3"]

    class MockResponse:
        def __init__(self):
            self.status_code = 200
            self.headers = {'Content-Type': 'text/html'}
            self.text = "<html><body>Test content</body></html>"
        def raise_for_status(self): pass

    async def mock_get(*args, **kwargs):
        await asyncio.sleep(0.5)
        return MockResponse()

    with patch('httpx.AsyncClient.get', side_effect=mock_get):
        start = time.time()
        res = await scrape_pages(titles, urls)
        duration = time.time() - start

        print(f"Time taken: {duration:.2f}s")
        assert duration >= 0.5
        # Ensure it runs concurrently (sequential would take ~1.5s)
        assert duration < 1.0

if __name__ == "__main__":
    asyncio.run(test_scrape_pages_parallel())
