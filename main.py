import unittest
from my_code import Add

class TestMyMethods(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(Add(""), 0)

    def test_add(self):
        self.assertEqual(Add("1,2"), 3)

    def test_number(self):
        self.assertEqual(Add("1"), 1)

    def test_add_multiple(self):
        self.assertEqual(Add("1,2,3"), 6)

    def test_value_error(self):
        with self.assertRaises(ValueError):
            Add("1,,")

    def test_value_error_literka(self):
        with self.assertRaises(ValueError):
            Add("1,a")

    def test_n(self):
        self.assertEqual(Add("1\n2,3"), 6)

if __name__ == " __main__ ":
    unittest.main()