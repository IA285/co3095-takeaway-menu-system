import pytest
from src.data.customer_details import (
    validate_name, validate_phone, get_customer_details,
)

def fake_input(monkeypatch, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(answers))

# Black-box: equivalence partitioning (valid and invalid classes)
@pytest.mark.parametrize("name", ["Ann", "Ann Lee", "Mary-Jane", "O'Brien", "José"])
def test_valid_names(name):
    assert validate_name(name) is True

@pytest.mark.parametrize("name", ["", "   ", "Ann3", "Ann!", "123", "-", "'", None])
def test_invalid_names(name):
    assert validate_name(name) is False

@pytest.mark.parametrize("phone", [
    "07123456789",         # 11 digits starting with 0
    "07123 456 789",       # spaces ignored
    "02012345678",         # landline
    "+447123456789",       # +44 and 10 digits
    "+44 7123 456789",     # +44 with spaces
])
def test_valid_phones(phone):
    assert validate_phone(phone) is True

# Black-box: boundary value analysis (digit counts)
@pytest.mark.parametrize("phone", [
    "0712345678",          # 10 digits, one too few
    "071234567890",        # 12 digits, one too many
    "+44712345678",        # 9 digits after +44
    "+4471234567890",      # 11 digits after +44
])
def test_phone_length_boundaries(phone):
    assert validate_phone(phone) is False

@pytest.mark.parametrize("phone", [
    "", "17123456789", "447123456789", "0712345678a",
    "07123-456789", "++447123456789", "+07123456789", None,
])
def test_invalid_phones(phone):
    assert validate_phone(phone) is False

# get_customer_details: input loop paths
def test_details_valid_first_time(monkeypatch):
    fake_input(monkeypatch, ["Ann Lee", "07123 456 789"])
    assert get_customer_details() == {"name": "Ann Lee", "phone": "07123456789"}

def test_details_strips_name_spaces(monkeypatch):
    fake_input(monkeypatch, ["  Ann  ", "07123456789"])
    assert get_customer_details()["name"] == "Ann"

def test_details_asks_again_on_invalid_input(monkeypatch, capsys):
    fake_input(monkeypatch, ["", "Ann3", "Ann Lee", "123", "07123456789"])
    result = get_customer_details()
    out = capsys.readouterr().out
    assert result == {"name": "Ann Lee", "phone": "07123456789"}
    assert out.count("Invalid name") == 2
    assert out.count("Invalid phone number") == 1