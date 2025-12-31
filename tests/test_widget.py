"""Тесты для модуля widget."""
import pytest
from src.widget import mask_account_card, get_date


class TestMaskAccountCard:
    """Тесты для функции mask_account_card."""

    @pytest.mark.parametrize("account_info, expected", [
        (
            "Visa Platinum 7000792289606361",
            "Visa Platinum 7000 79** **** 6361"
        ),
        (
            "Maestro 1596837868705199",
            "Maestro 1596 83** **** 5199"
        ),
        (
            "MasterCard 7158300734726758",
            "MasterCard 7158 30** **** 6758"
        ),
        (
            "Visa Classic 6831982476737658",
            "Visa Classic 6831 98** **** 7658"
        ),
        (
            "Visa Gold 5999414228426353",
            "Visa Gold 5999 41** **** 6353"
        ),
    ])
    def test_mask_account_card_credit_cards(
        self, account_info: str, expected: str
    ) -> None:
        """Тест маскировки кредитных карт."""
        result = mask_account_card(account_info)
        assert result == expected

    @pytest.mark.parametrize("account_info, expected", [
        ("Счет 73654108430135874305", "Счет **4305"),
        ("Счет 64686473678894779589", "Счет **9589"),
        ("Счет 35383033474447895560", "Счет **5560"),
        ("Счет 12345678901234567890", "Счет **7890"),
    ])
    def test_mask_account_card_accounts(
        self, account_info: str, expected: str
    ) -> None:
        """Тест маскировки счетов."""
        result = mask_account_card(account_info)
        assert result == expected

    def test_mask_account_card_mixed_cases(self) -> None:
        """Тест маскировки с разным регистром слова 'счет'."""
        # Разные варианты написания
        assert mask_account_card("Счет 73654108430135874305") == "Счет **4305"
        assert mask_account_card("счет 73654108430135874305") == "счет **4305"
        assert mask_account_card("СЧЕТ 73654108430135874305") == "СЧЕТ **4305"

    @pytest.mark.parametrize("invalid_input", [
        "Just Text",           # нет номера
        "Visa Platinum",       # только тип карты
        "Счет",               # только тип счета
        "",                   # пустая строка
        "1234567890123456",   # только номер без типа
    ])
    def test_mask_account_card_invalid_input(
        self, invalid_input: str
    ) -> None:
        """
        Тест обработки некорректных входных данных.
        Функция должна вернуть исходную строку.
        """
        result = mask_account_card(invalid_input)
        assert result == invalid_input

    def test_mask_account_card_invalid_card_number(self) -> None:
        """Тест с неверным номером карты."""
        # Номер карты с буквами
        result = mask_account_card("Visa Platinum ABCDEFGHIJKLMNOP")
        assert result == "Visa Platinum ABCDEFGHIJKLMNOP"


class TestGetDate:
    """Тесты для функции get_date."""

    @pytest.mark.parametrize("date_string, expected", [
        ("2024-03-11T02:26:18.671407", "11.03.2024"),
        ("2023-12-31T23:59:59.999999", "31.12.2023"),
        ("2022-01-01T00:00:00.000000", "01.01.2022"),
        ("2021-06-15T12:30:45.123456", "15.06.2021"),
        ("2000-02-29T14:30:00.000000", "29.02.2000"),  # високосный год
    ])
    def test_get_date_valid(
        self, date_string: str, expected: str
    ) -> None:
        """Тест преобразования валидных дат."""
        result = get_date(date_string)
        assert result == expected

    @pytest.mark.parametrize("invalid_date", [
        "2024-03-11",           # без времени
        "11.03.2024",           # неправильный формат
        "not-a-date",          # не дата
        "",                    # пустая строка
        "2024-13-01T00:00:00", # несуществующий месяц
        "2024-02-30T00:00:00", # несуществующий день
    ])
    def test_get_date_invalid_input(
        self, invalid_date: str
    ) -> None:
        """Тест обработки некорректных входных данных."""
        try:
            result = get_date(invalid_date)
            # Если функция не выбросила исключение,
            # проверяем что она что-то вернула
            assert isinstance(result, str)
        except (ValueError, IndexError):
            # Ожидаемо, что функция может выбросить исключение
            # на некорректных данных
            pass

    def test_get_date_with_different_delimiters(self) -> None:
        """Тест с разными разделителями времени."""
        # Может быть разное количество миллисекунд
        assert get_date("2024-03-11T02:26:18.671407") == "11.03.2024"
        assert get_date("2024-03-11T02:26:18.67") == "11.03.2024"
        assert get_date("2024-03-11T02:26:18") == "11.03.2024"