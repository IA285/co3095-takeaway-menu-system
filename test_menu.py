import pytest
from menu import show_menu, show_order, get_total, ask_quantity, take_order

def fake_input(monkeypatch, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(answers))

# US-02
def test_show_menu_format(capsys):
    show_menu({1: ("Burger", 5.50)})
    assert "1. Burger - £5.50" in capsys.readouterr().out

def test_show_menu_two_decimals(capsys):
    show_menu({2: ("Fries", 2)})
    assert "£2.00" in capsys.readouterr().out

def test_show_menu_empty(capsys):
    show_menu({})
    assert "The menu is empty." in capsys.readouterr().out

