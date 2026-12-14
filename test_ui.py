import unittest
from unittest.mock import patch
from report_service import ask_user_for_project_id


class TestUserInterface(unittest.TestCase):
    @patch('builtins.input', return_value='2')
    def test_valid_input(self, mock_input):
        result = ask_user_for_project_id()
        self.assertEqual(result, 2)

    @patch('builtins.input', side_effect=['два', '2'])
    def test_invalid_then_valid_input(self, mock_input):
        result = ask_user_for_project_id()
        self.assertEqual(result, 2)
        self.assertEqual(mock_input.call_count, 2)


if __name__ == '__main__':
    unittest.main()