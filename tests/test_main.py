import unittest
from unittest.mock import MagicMock, patch
import main

class TestMainChatbot(unittest.TestCase):

    def test_get_client_success(self):
        mock_openai_cls = MagicMock()
        with patch.object(main, "OpenAI", mock_openai_cls):
            with patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}):
                client = main.get_client()
                self.assertIsNotNone(client)
                mock_openai_cls.assert_called_once_with(
                    api_key="test-key",
                    base_url="https://api.groq.com/openai/v1"
                )

    def test_get_client_missing_openai(self):
        with patch.object(main, "OpenAI", None):
            with self.assertRaises(RuntimeError):
                main.get_client()

    def test_get_chatbot_response_empty_prompt(self):
        res = main.get_chatbot_response("")
        self.assertEqual(res, "")

    def test_get_chatbot_response_success(self):
        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_choice = MagicMock()
        mock_choice.message.content = "Hello there!"
        mock_response.choices = [mock_choice]
        mock_client.chat.completions.create.return_value = mock_response

        res = main.get_chatbot_response("Hi", client=mock_client)
        self.assertEqual(res, "Hello there!")
        mock_client.chat.completions.create.assert_called_once_with(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "Hi"}],
            temperature=0.7,
            max_tokens=250
        )

    @patch("builtins.input", side_effect=["exit"])
    @patch("builtins.print")
    @patch("main.get_client")
    def test_main_exit(self, mock_get_client, mock_print, mock_input):
        main.main()
        mock_print.assert_any_call("Goodbye.")

    @patch("builtins.input", side_effect=["Hello", "exit"])
    @patch("builtins.print")
    @patch("main.get_chatbot_response", return_value="Mocked response")
    @patch("main.get_client")
    def test_main_chat_flow(self, mock_get_client, mock_get_response, mock_print, mock_input):
        main.main()
        mock_get_response.assert_called_once_with("Hello", client=mock_get_client.return_value)
        mock_print.assert_any_call("\nAI:", "Mocked response")

if __name__ == "__main__":
    unittest.main()
