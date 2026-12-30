import pytest
from src.data.customer_editor import edit_customer_details, show_customer_details

DETAILS = {"name": "Ann Lee", "phone": "07123456789"}

def fake_input(monkeypatch, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(answers))

# show_customer_details
def test_show_details(capsys):
    show_customer_details(DETAILS)
    out = capsys.readouterr().out
    assert "Name: Ann Lee" in out
    assert "Phone: 07123456789" in out

# No details
@pytest.mark.parametrize("details", [None, {}, {"name": "Ann"}])
def test_no_details(details, capsys):
    assert edit_customer_details(details) == details
    assert "No details to edit" in capsys.readouterr().out

# Finish
def test_finish_immediately_returns_same_details(monkeypatch):
    fake_input(monkeypatch, ["0"])
    assert edit_customer_details(DETAILS) == DETAILS

# Edit name
def test_edit_name_valid(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "Bob O'Neil", "0"])
    result = edit_customer_details(DETAILS)
    assert result == {"name": "Bob O'Neil", "phone": "07123456789"}
    assert "Name: Bob O'Neil" in capsys.readouterr().out

def test_edit_name_invalid_keeps_old(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "Bob3", "0"])
    result = edit_customer_details(DETAILS)
    assert result["name"] == "Ann Lee"
    assert "Invalid name" in capsys.readouterr().out

def test_edit_name_blank_cancels(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "", "0"])
    assert edit_customer_details(DETAILS)["name"] == "Ann Lee"
    assert "Change cancelled" in capsys.readouterr().out

# Edit phone
def test_edit_phone_valid_removes_spaces(monkeypatch):
    fake_input(monkeypatch, ["2", "+44 7123 456780", "0"])
    assert edit_customer_details(DETAILS)["phone"] == "+447123456780"

def test_edit_phone_invalid_keeps_old(monkeypatch, capsys):
    fake_input(monkeypatch, ["2", "12345", "0"])
    assert edit_customer_details(DETAILS)["phone"] == "07123456789"
    assert "Invalid phone number" in capsys.readouterr().out

def test_edit_phone_blank_cancels(monkeypatch, capsys):
    fake_input(monkeypatch, ["2", "   ", "0"])
    assert edit_customer_details(DETAILS)["phone"] == "07123456789"
    assert "Change cancelled" in capsys.readouterr().out

# Menu choices
@pytest.mark.parametrize("choice", ["x", "3", "", "-1"])
def test_invalid_choice(monkeypatch, capsys, choice):
    fake_input(monkeypatch, [choice, "0"])
    edit_customer_details(DETAILS)
    assert "Invalid choice. Please try again." in capsys.readouterr().out

# Several edits in one session, and the original is not modified
def test_multiple_edits_and_original_unchanged(monkeypatch):
    original = {"name": "Ann Lee", "phone": "07123456789"}
    fake_input(monkeypatch, ["1", "Cara", "2", "02012345678", "0"])
    result = edit_customer_details(original)
    assert result == {"name": "Cara", "phone": "02012345678"}
    assert original == {"name": "Ann Lee", "phone": "07123456789"}