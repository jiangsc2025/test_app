"""Unit tests for app.py."""
import unittest
from unittest.mock import patch, mock_open


class TestAppMain(unittest.TestCase):
    """Tests for the main function in app.py."""

    @patch('sys.argv', ['app.py', 'Hello World'])
    @patch('app.os.makedirs')
    @patch('app.os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open)
    def test_writes_message_to_file(self, mock_file, mock_exists,
                                     mock_makedirs, mock_argv):
        from app import main
        main()
        mock_file.assert_any_call("data/output.txt", "w")
        mock_file.return_value.write.assert_called_once_with("Hello World")
        mock_makedirs.assert_called_once_with("data", exist_ok=True)

    @patch('sys.argv', ['app.py', ''])
    @patch('app.os.makedirs')
    @patch('app.os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open)
    def test_writes_empty_message(self, mock_file, mock_exists,
                                   mock_makedirs, mock_argv):
        from app import main
        main()
        mock_file.return_value.write.assert_called_once_with("")

    @patch('sys.argv', ['app.py'])
    def test_exits_without_argument(self):
        from app import main
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['app.py', 'Test'])
    @patch('app.os.makedirs')
    @patch('app.os.path.exists', return_value=False)
    @patch('builtins.open', new_callable=mock_open)
    def test_exits_when_file_missing(self, mock_file, mock_exists,
                                      mock_makedirs, mock_argv):
        from app import main
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['app.py', 'Some message'])
    @patch('app.os.makedirs')
    @patch('app.os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open,
           read_data='Some message')
    def test_verifies_content(self, mock_file, mock_exists,
                               mock_makedirs, mock_argv):
        from app import main
        main()
        mock_file.assert_any_call("data/output.txt", "r")
        mock_file.return_value.read.assert_called()


if __name__ == '__main__':
    unittest.main()
