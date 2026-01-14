"""Тесты для модуля widget."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from src.widget import mask_account_card, get_date


def test_mask_account_card_visa():
    """Тест маскировки карты."""
    result = mask_account_card("Visa Platinum 7000792289606361")
    assert result == "Visa Platinum 7000 79** **** 6361"


def test_mask_account_card_account():
    """Тест маскировки счета."""
    result = mask_account_card("Счет 73654108430135874305")
    assert result == "Счет **4305"


def test_mask_account_card_invalid():
    """Тест маскировки с неверным номером."""
    result = mask_account_card("Visa Platinum abcdef")
    assert result == "Visa Platinum abcdef"


def test_mask_account_card_empty():
    """Тест маскировки с пустой строкой."""
    result = mask_account_card("")
    assert result == ""


def test_get_date():
    """Тест преобразования даты."""
    result = get_date("2024-03-11T02:26:18.671407")
    assert result == "11.03.2024"


def test_get_date_invalid():
    """Тест преобразования неверной даты."""
    try:
        result = get_date("invalid-date")
        # Если функция не упала, результат должен быть строкой
        assert isinstance(result, str)
    except (ValueError, IndexError):
        # Исключение тоже допустимо
        pass
