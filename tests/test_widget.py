"""Тесты для модуля widget."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402
from src.widget import get_date  # noqa: E402
from src.widget import mask_account_card  # noqa: E402


class TestMaskAccountCard:
    """Тесты для функции mask_account_card."""

    @pytest.mark.parametrize(
        "account_info, expected",
        [
            (
                "Visa Platinum 7000792289606361",
                "Visa Platinum 7000 79** **** 6361",
            ),
            (
                "Maestro 1596837868705199",
                "Maestro 1596 83** **** 5199",
            ),
            (
                "Счет 73654108430135874305",
                "Счет **4305",
            ),
        ],
    )
    def test_mask_account_card(self, account_info, expected):
        """Тест маскировки карт и счетов."""
        result = mask_account_card(account_info)
        assert result == expected

    def test_mask_account_card_invalid_input(self):
        """Тест маскировки с некорректным вводом."""
        result = mask_account_card("Visa Platinum abcdef")
        assert result == "Visa Platinum abcdef"

    def test_mask_account_card_empty_input(self):
        """Тест маскировки с пустым вводом."""
        result = mask_account_card("")
        assert result == ""


class TestGetDate:
    """Тесты для функции get_date."""

    def test_get_date(self):
        """Тест преобразования даты."""
        result = get_date("2024-03-11T02:26:18.671407")
        assert result == "11.03.2024"

    def test_get_date_invalid_format(self):
        """Тест преобразования даты в неправильном формате."""
        try:
            result = get_date("not-a-date")
            assert isinstance(result, str)
        except (ValueError, IndexError):
            pass
