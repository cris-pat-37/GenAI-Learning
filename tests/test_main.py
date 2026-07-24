import unittest
from unittest.mock import MagicMock, patch
import main

class TestMainChatbot(unittest.TestCase):
    @patch("main.OpenAI")
    def test_get_client(self, mock_openai):
        mock_instance = MagicMock()
        mock_openai.return_value = mock_instance
        client = main.get_client()
        self.assertIsNotNone(client)

    def test_get_response(self):
        mock_client = MagicMock()
        mock_completion = MagicMock()
        mock_completion.choices = [MagicMock()]
        mock_completion.choices[0].message.content = "Hello! How can I help you today?"
        mock_client.chat.completions.create.return_value = mock_completion

        response = main.get_response("Hello", client=mock_client)
        self.assertEqual(response, "Hello! How can I help you today?")
        mock_client.chat.completions.create.assert_called_once_with(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "Hello"}],
            temperature=0.7,
            max_tokens=250
        )

    @patch("builtins.input", side_effect=["exit"])
    @patch("builtins.print")
    def test_main_exit(self, mock_print, mock_input):
        with patch("main.get_client"):
            main.main()
            mock_print.assert_any_call("Goodbye.")

    @patch("builtins.input", side_effect=["hi", "exit"])
    @patch("main.get_response", return_value="Hello there!")
    @patch("builtins.print")
    def test_main_chat_flow(self, mock_print, mock_get_response, mock_input):
        with patch("main.get_client"):
            main.main()
            mock_get_response.assert_called_once()
            mock_print.assert_any_call("\nAI:", "Hello there!")

if __name__ == "__main__":
    unittest.main()
