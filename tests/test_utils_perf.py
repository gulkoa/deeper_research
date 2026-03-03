import unittest
from unittest.mock import patch

from legacy.utils import _get_summarization_model


class TestUtilsPerf(unittest.TestCase):
    def setUp(self):
        # Clear the cache before each test
        _get_summarization_model.cache_clear()

    @patch('legacy.utils.init_chat_model')
    def test_get_summarization_model_caching(self, mock_init_chat_model):
        """
        Verify that _get_summarization_model caches the init_chat_model call.
        """
        mock_init_chat_model.return_value = "mock_model"

        model = "openai:gpt-4.1-mini"
        model_provider = "openai"
        max_retries = 2
        extra_kwargs_tuple = tuple()

        # Call the cached function multiple times with the same arguments
        result1 = _get_summarization_model(model, model_provider, max_retries, extra_kwargs_tuple)
        result2 = _get_summarization_model(model, model_provider, max_retries, extra_kwargs_tuple)
        result3 = _get_summarization_model(model, model_provider, max_retries, extra_kwargs_tuple)

        # Assert the result is consistent
        self.assertEqual(result1, "mock_model")
        self.assertEqual(result2, "mock_model")
        self.assertEqual(result3, "mock_model")

        # Assert init_chat_model was only called once
        mock_init_chat_model.assert_called_once_with(
            model=model,
            model_provider=model_provider,
            max_retries=max_retries
        )

        # Call with different arguments
        _ = _get_summarization_model("anthropic:claude-3-5-sonnet", "anthropic", max_retries, tuple([("betas", tuple(["extended-cache-ttl-2025-04-11"]))]))

        # Assert init_chat_model was called a second time
        self.assertEqual(mock_init_chat_model.call_count, 2)
        mock_init_chat_model.assert_called_with(
            model="anthropic:claude-3-5-sonnet",
            model_provider="anthropic",
            max_retries=max_retries,
            betas=tuple(["extended-cache-ttl-2025-04-11"])
        )

if __name__ == '__main__':
    unittest.main()