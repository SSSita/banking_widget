"""Тесты для модуля widget."""
from src.widget import get_date, mask_account_card


def test_mask_account_card_visa():
    """Тест маскировки карты Visa."""
    result = mask_account_card("Visa Platinum 7000792289606361")
    expected = "Visa Platinum 7000 79** **** 6361"
    assert result == expected


def test_mask_account_card_maestro():
    """Тест маскировки карты Maestro."""
    result = mask_account_card("Maestro 1596837868705199")
    expected = "Maestro 1596 83** **** 5199"
    assert result == expected


def test_mask_account_card_account():
    """Тест маскировки счета."""
    result = mask_account_card("Счет 73654108430135874305")
    expected = "Счет **4305"
    assert result == expected


def test_get_date():
    """Тест преобразования даты."""
    result = get_date("2024-03-11T02:26:18.671407")
    expected = "11.03.2024"
    assert result == expected
