from src.menu.search_menu import search_menu

MENU = {
    1: ("Burger", 5.50),
    2: ("Fries", 2.00),
    3: ("Drink", 1.00),
    4: ("Milkshake", 3.50),
}

def test_single_match_format(capsys):
    result = search_menu(MENU, "burger")
    assert result == {1: ("Burger", 5.50)}
    assert "1. Burger - £5.50" in capsys.readouterr().out

def test_case_insensitive_partial_match():
    assert search_menu(MENU, "BURG") == {1: ("Burger", 5.50)}

def test_multiple_matches():
    result = search_menu(MENU, "r")  # Burger, Fries, Drink
    assert set(result) == {1, 2, 3}

def test_price_two_decimals(capsys):
    search_menu(MENU, "fries")
    assert "£2.00" in capsys.readouterr().out

def test_no_match(capsys):
    assert search_menu(MENU, "pizza") == {}
    assert "No items found" in capsys.readouterr().out

def test_empty_keyword(capsys):
    assert search_menu(MENU, "") == {}
    assert "Please enter a keyword" in capsys.readouterr().out

def test_whitespace_only_keyword(capsys):
    assert search_menu(MENU, "   ") == {}
    assert "Please enter a keyword" in capsys.readouterr().out

def test_keyword_with_surrounding_spaces():
    assert search_menu(MENU, "  fries ") == {2: ("Fries", 2.00)}

def test_empty_menu(capsys):
    assert search_menu({}, "burger") == {}
    assert "No items found" in capsys.readouterr().out