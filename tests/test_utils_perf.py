import unittest
from unittest.mock import patch

from open_deep_research.utils import _get_summarization_model

class TestUtilsPerf(unittest.TestCase):
    def setUp(self):
        # Clear cache before each test to ensure isolated testing
        _get_summarization_model.cache_clear()

    @patch('open_deep_research.utils.init_chat_model')
    def test_get_summarization_model_cache(self, mock_init_chat_model):
        """
        Verify that _get_summarization_model caches the model initialization.
        """
        # Set up the mock to return a mock model
        mock_model = mock_init_chat_model.return_value
        mock_model.with_structured_output.return_value = mock_model
        mock_model.with_retry.return_value = mock_model

        # Call the function multiple times with the same parameters
        model_name = "openai:gpt-4o-mini"
        max_tokens = 1000
        api_key = "fake-key"
        max_retries = 3

        for _ in range(5):
            _get_summarization_model(model_name, max_tokens, api_key, max_retries)

        # Assert that init_chat_model was only called once despite 5 invocations
        mock_init_chat_model.assert_called_once_with(
            model=model_name,
            max_tokens=max_tokens,
            api_key=api_key,
            tags=["langsmith:nostream"]
        )

        # Test with different parameters to ensure it caches correctly per unique argument combination
        _get_summarization_model("openai:gpt-4o", max_tokens, api_key, max_retries)
        self.assertEqual(mock_init_chat_model.call_count, 2)

if __name__ == "__main__":
    unittest.main()
