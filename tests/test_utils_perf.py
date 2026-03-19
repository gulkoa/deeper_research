import unittest
from unittest.mock import patch
from open_deep_research.utils import _get_summarization_model

class TestUtilsPerf(unittest.TestCase):
    def test_lru_cache_behavior(self):
        with patch('open_deep_research.utils.init_chat_model') as mock_init:
            # First call should hit init_chat_model
            _get_summarization_model("openai:gpt-4o-mini", 8192, "fake_key", 3)
            self.assertEqual(mock_init.call_count, 1)

            # Second call with same args should be cached
            _get_summarization_model("openai:gpt-4o-mini", 8192, "fake_key", 3)
            self.assertEqual(mock_init.call_count, 1)

            # Third call with different args should miss cache and hit init_chat_model
            _get_summarization_model("openai:gpt-4", 8192, "fake_key", 3)
            self.assertEqual(mock_init.call_count, 2)

if __name__ == '__main__':
    unittest.main()
