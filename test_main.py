import io
import unittest
from contextlib import redirect_stdout

from main import test


class TestMain(unittest.TestCase):
    def test_test_function_output(self):
        output = io.StringIO()

        with redirect_stdout(output):
            test()

        self.assertEqual(output.getvalue(), "Hello, new function\n")


if __name__ == "__main__":
    unittest.main()