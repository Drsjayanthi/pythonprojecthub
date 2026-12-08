
import unittest
from app import add


class TestApplication(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)


if __name__ == "__main__":
    unittest.main()
