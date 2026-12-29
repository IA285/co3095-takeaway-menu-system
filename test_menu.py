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

# US-10
def test_ask_quantity_rejects_non_numbers(monkeypatch, capsys):
    fake_input(monkeypatch, ["abc", "3"])
    assert ask_quantity("How many? ") == 3
    assert "Please enter a whole number." in capsys.readouterr().out

def test_take_order_add_then_checkout(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "2", "c"])
    take_order()
    out = capsys.readouterr().out
    assert "Added: 2 x Burger" in out
    assert "Final total: £11.00" in out

def test_take_order_invalid_input(monkeypatch, capsys):
    fake_input(monkeypatch, ["x", "99", "c"])
    take_order()
    assert "Invalid input. Please try again." in capsys.readouterr().out

def test_take_order_same_item_twice_merges(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "1", "1", "2", "c"])
    take_order()
    assert "Burger x3" in capsys.readouterr().out

def test_remove_more_than_ordered(monkeypatch, capsys):
    fake_input(monkeypatch, ["1", "1", "r", "1", "5", "c"])
    take_order()
    assert "You only have 1." in capsys.readouterr().out


# US-11
def test_show_order_empty(capsys):
    show_order([])
    assert "Your order is empty." in capsys.readouterr().out

def test_show_order_line(capsys):
    show_order([["Burger", 5.50, 2]])
    assert "1. Burger x2 - £11.00" in capsys.readouterr().out

def test_get_total():
    assert get_total([["Burger", 5.50, 2], ["Fries", 2.00, 1]]) == 13.00
