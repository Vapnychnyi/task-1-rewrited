import unittest
from main import reverse_text

class TestReverseText(unittest.TestCase):


    def test_normal_words(self):
        self.assertEqual(reverse_text("a1bcd efg!h"), "d1cba hgf!e")
        self.assertEqual(reverse_text("hello world"), "olleh dlrow")


    def test_empty_string(self):
        self.assertEqual(reverse_text(""), "")

    def test_only_spaces(self):
        self.assertEqual(reverse_text("        "), "        ")
        pass

    def test_only_numbers(self):
        self.assertEqual(reverse_text("111111111"), "111111111")
        pass

    def test_complex_whitespace_and_single_char(self):
        self.assertEqual(reverse_text("\n\n a  \n\n"), "\n\n a  \n\n")
        pass


if __name__ == '__main__':
    unittest.main()