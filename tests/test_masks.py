"""Тесты для модуля masks."""
import pytest
from src.masks import get_mask_card_number, get_mask_account


class TestGetMaskCardNumber:
    """Тесты для функции get_mask_card_number."""

    @pytest.mark.parametrize("card_number, expected", [
        (7000792289606361, "7000 79** **** 6361"),
        (1596837868705199, "1596 83** **** 5199"),
        (7158300734726758, "7158 30** **** 6758"),
        (1111222233334444, "1111 22** **** 4444"),
        (9999888877776666, "9999 88** **** 6666"),
    ])
    def test_get_mask_card_number_valid(
        self, card_number: int, expected: str
    ) -> None:
        """Тест маскировки валидных номеров карт."""
        result = get_mask_card_number(card_number)
        assert result == expected

    def test_get_mask_card_number_invalid_length(self) -> None:
        """Тест маскировки номера карты с неверной длиной."""
        with pytest.raises(ValueError, match="Номер карты должен содержать 16 цифр"):
            get_mask_card_number(12345)

    def test_get_mask_card_number_short(self) -> None:
        """Тест маскировки короткого номера карты."""
        with pytest.raises(ValueError):
            get_mask_card_number(123456789012345)  # 15 цифр

    def test_get_mask_card_number_long(self) -> None:
        """Тест маскировки длинного номера карты."""
        with pytest.raises(ValueError):
            get_mask_card_number(12345678901234567)  # 17 цифр


class TestGetMaskAccount:
    """Тесты для функции get_mask_account."""

    @pytest.mark.parametrize("account_number, expected", [
        (73654108430135874305, "**4305"),
        (64686473678894779589, "**9589"),
        (35383033474447895560, "**5560"),
        (1234567890, "**7890"),
        (99999999999999999999, "**9999"),
    ])
    def test_get_mask_account_valid(
        self, account_number: int, expected: str
    ) -> None:
        """Тест маскировки валидных номеров счетов."""
        result = get_mask_account(account_number)
        assert result == expected

    @pytest.mark.parametrize("account_number", [
        123,      # 3 цифры
        12,       # 2 цифры
        1,        # 1 цифра
        0,        # 1 цифра (0)
    ])
    def test_get_mask_account_too_short(
        self, account_number: int
    ) -> None:
        """Тест маскировки слишком коротких номеров счетов."""
        with pytest.raises(
            ValueError,
            match="Номер счета должен содержать минимум 4 цифры"
        ):
            get_mask_account(account_number)

    def test_get_mask_account_exactly_4_digits(self) -> None:
        """Тест маскировки номера счета ровно с 4 цифрами."""
        result = get_mask_account(1234)
        assert result == "**1234"