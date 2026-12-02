import unittest
from unittest.mock import Mock

from app.response_handler import console, display_response


class TestResponseHandler(unittest.TestCase):

    def test_non_json_response_is_displayed_safely(self):
        response = Mock()
        response.status_code = 200
        response.ok = True
        response.headers = {}
        response.text = "<html>This is not JSON</html>"
        response.elapsed.total_seconds.return_value = 0.01
        response.json.side_effect = ValueError("Response is not JSON")

        with console.capture() as capture:
            display_response(response)

        output = capture.get()

        self.assertIn("200 - SUCCESS", output)
        self.assertIn("This is not JSON", output)


if __name__ == "__main__":
    unittest.main()