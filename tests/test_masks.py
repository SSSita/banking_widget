"""Тесты для модуля masks."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # ВАЖНО: добавить этот импорт!
from src.masks import get_mask_card_number, get_mask_account


def test_get_mask_card_number():
    """Тест маскировки номера карты."""
    result = get_mask_card_number(7000792289606361)
    assert result == "7000 79** **** 6361"


def test_get_mask_card_number_invalid():
    """Тест маскировки номера карты с неверной длиной."""
    with pytest.raises(ValueError):
        get_mask_card_number(12345)


def test_get_mask_account():
    """Тест маскировки номера счета."""
    result = get_mask_account(73654108430135874305)
    assert result == "**4305"


def test_get_mask_account_short():
    """Тест маскировки короткого номера счета."""
    with pytest.raises(ValueError):
        get_mask_account(123)
