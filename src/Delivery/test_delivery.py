import unittest
from unittest.mock import patch
from Delivery.delivery_address import text_details, num_details, postcode_details


class TestTextDetails(unittest.TestCase):
    def test_accepts_text(self):
        with patch("builtins.input", side_effect=["John"]):
            self.assertEqual(text_details("Name: "), "John")

    def test_rejects_number_then_accepts_text(self):
        with patch("builtins.input", side_effect=["42", "John"]):
            self.assertEqual(text_details("Name: "), "John")

    def test_rejects_empty_then_accepts_text(self):
        with patch("builtins.input", side_effect=["", "John"]):
            self.assertEqual(text_details("Name: "), "John")

class TestNumDetails(unittest.TestCase):
    def test_returns_integer(self):
        with patch("builtins.input", side_effect=["42"]):
            self.assertEqual(num_details("House number: "), 42)

    def test_rejects_text_then_accepts_number(self):
        with patch("builtins.input", side_effect=["abc", "7"]):
            self.assertEqual(num_details("House number: "), 7)

    def test_strips_spaces(self):
        with patch("builtins.input", side_effect=["  12  "]):
            self.assertEqual(num_details("House number: "), 12)


class TestPostcodeDetails(unittest.TestCase):
    def test_accepts_valid_postcode_with_space(self):
        with patch("builtins.input", side_effect=["SW1A 1AA"]):
            self.assertEqual(postcode_details("Postcode: "), "SW1A 1AA")

    def test_accepts_minimum_length(self):
        with patch("builtins.input", side_effect=["EC1A1BB"]):
            self.assertEqual(postcode_details("Postcode: "), "EC1A1BB")

    def test_rejects_too_short_then_accepts(self):
        with patch("builtins.input", side_effect=["1", "SW1A 1AA"]):
            self.assertEqual(postcode_details("Postcode: "), "SW1A 1AA")

    def test_rejects_six_characters_then_accepts(self):
        with patch("builtins.input", side_effect=["M11AE", "SW1A 1AA"]):
            self.assertEqual(postcode_details("Postcode: "), "SW1A 1AA")

    def test_rejects_too_long_then_accepts(self):
        with patch("builtins.input", side_effect=["ABCDEFGHIJ", "SW1A 1AA"]):
            self.assertEqual(postcode_details("Postcode: "), "SW1A 1AA")

    def test_rejects_empty_then_accepts(self):
        with patch("builtins.input", side_effect=["", "SW1A 1AA"]):
            self.assertEqual(postcode_details("Postcode: "), "SW1A 1AA")

if __name__ == "__main__":
    unittest.main()
