import unittest
from unittest.mock import patch
from open_deep_research.utils import _get_summarization_model

class TestUtilsPerf(unittest.TestCase):
    def test_get_summarization_model_caching(self):
        # Clear cache before test
        _get_summarization_model.cache_clear()

        with patch('open_deep_research.utils.init_chat_model') as mock_init:
            # First call should invoke init_chat_model
            _get_summarization_model("openai:gpt-4o-mini", 1000, "key", 3)
            mock_init.assert_called_once()

            # Second call with same args should use cache
            _get_summarization_model("openai:gpt-4o-mini", 1000, "key", 3)
            mock_init.assert_called_once()  # Call count shouldn't increase

            # Call with different args should invoke init_chat_model
            _get_summarization_model("openai:gpt-4o", 1000, "key", 3)
            self.assertEqual(mock_init.call_count, 2)

if __name__ == '__main__':
    unittest.main()
