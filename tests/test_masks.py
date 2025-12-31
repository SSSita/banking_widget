"""Тесты для модуля masks."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402
from src.masks import get_mask_account  # noqa: E402
from src.masks import get_mask_card_number  # noqa: E402


class TestGetMaskCardNumber:
    """Тесты для функции get_mask_card_number."""

    @pytest.mark.parametrize(
        "card_number, expected",
        [
            (7000792289606361, "7000 79** **** 6361"),
            (1596837868705199, "1596 83** **** 5199"),
            (7158300734726758, "7158 30** **** 6758"),
            (1111222233334444, "1111 22** **** 4444"),
        ],
    )
    def test_get_mask_card_number_valid(self, card_number, expected):
        """Тест маскировки валидных номеров карт."""
        result = get_mask_card_number(card_number)
        assert result == expected

    def test_get_mask_card_number_invalid_length(self):
        """Тест маскировки номера карты с неверной длиной."""
        with pytest.raises(ValueError):
            get_mask_card_number(12345)


class TestGetMaskAccount:
    """Тесты для функции get_mask_account."""

    @pytest.mark.parametrize(
        "account_number, expected",
        [
            (73654108430135874305, "**4305"),
            (64686473678894779589, "**9589"),
            (35383033474447895560, "**5560"),
        ],
    )
    def test_get_mask_account_valid(self, account_number, expected):
        """Тест маскировки валидных номеров счетов."""
        result = get_mask_account(account_number)
        assert result == expected

    def test_get_mask_account_too_short(self):
        """Тест маскировки слишком коротких номеров счетов."""
        with pytest.raises(ValueError):
            get_mask_account(123)
