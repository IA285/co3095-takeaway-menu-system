import unittest
from unittest.mock import patch

from payment_details import luhn_algorithm, card_details, csc_details, card_name


class PaymentDetailsTests(unittest.TestCase):

    def test_luhn_accepts_checksum_valid_number(self):
        # Synthetic test value; not a real payment card.
        self.assertTrue(luhn_algorithm("4242424242424242"))

    def test_luhn_rejects_checksum_invalid_number(self):
        self.assertFalse(luhn_algorithm("4242424242424243"))

    @patch("builtins.input", side_effect=["letters", "4242424242424242"])
    def test_card_details_reprompts_after_non_digit_input(self, mock_input):
        result = card_details("Card number: ")
        self.assertEqual(result, "4242424242424242")
        self.assertEqual(mock_input.call_count, 2)

    @patch("builtins.input", side_effect=["", "4242424242424243", "4242424242424242"])
    def test_card_details_reprompts_for_empty_and_invalid_luhn_input(self, mock_input):
        result = card_details("Card number: ")
        self.assertEqual(result, "4242424242424242")
        self.assertEqual(mock_input.call_count, 3)

    @patch("builtins.input", side_effect=["12", "123"])
    def test_csc_details_reprompts_when_length_is_not_three(self, mock_input):
        result = csc_details("CSC: ")
        self.assertEqual(result, "123")
        self.assertEqual(mock_input.call_count, 2)

    @patch("builtins.input", side_effect=["12345", "Alex Smith"])
    def test_card_name_reprompts_after_numeric_input(self, mock_input):
        result = card_name("Name: ")
        self.assertEqual(result, "Alex Smith")
        self.assertEqual(mock_input.call_count, 2)


if __name__ == "__main__":
    unittest.main()
