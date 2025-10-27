"""Тесты для модуля masks."""
import pytest

from src.masks import get_mask_account, get_mask_card_number


def test_get_mask_card_number():
    """Тест маскировки номера карты."""
    assert get_mask_card_number(7000792289606361) == "7000 79** **** 6361"


def test_get_mask_card_number_invalid():
    """Тест маскировки номера карты с неверной длиной."""
    with pytest.raises(ValueError):
        get_mask_card_number(12345)


def test_get_mask_account():
    """Тест маскировки номера счета."""
    assert get_mask_account(73654108430135874305) == "**4305"


def test_get_mask_account_short():
    """Тест маскировки короткого номера счета."""
    with pytest.raises(ValueError):
        get_mask_account(123)
