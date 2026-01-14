"""Тесты для модуля generators."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402

from src.generators import card_number_generator  # noqa: E402
from src.generators import filter_by_currency  # noqa: E402
from src.generators import transaction_descriptions  # noqa: E402


@pytest.fixture
def sample_transactions():
    """Фикстура с транзакциями для тестирования."""
    return [
        {
            "id": 1,
            "operationAmount": {
                "amount": "100.00",
                "currency": {"code": "USD", "name": "Доллары"}
            },
            "description": "Перевод организации",
        },
        {
            "id": 2,
            "operationAmount": {
                "amount": "200.00",
                "currency": {"code": "EUR", "name": "Евро"}
            },
            "description": "Перевод со счета на счет",
        },
        {
            "id": 3,
            "operationAmount": {
                "amount": "300.00",
                "currency": {"code": "USD", "name": "Доллары"}
            },
            "description": "Перевод с карты на карту",
        },
        {
            "id": 4,
            "operationAmount": {
                "amount": "400.00",
                "currency": {"code": "RUB", "name": "Рубли"}
            },
            "description": "Оплата услуг",
        },
    ]


class TestFilterByCurrency:
    """Тесты для функции filter_by_currency."""

    def test_filter_by_currency_usd(self, sample_transactions):
        """Тест фильтрации по USD."""
        usd_gen = filter_by_currency(sample_transactions, "USD")
        results = list(usd_gen)
        assert len(results) == 2
        assert results[0]["id"] == 1
        assert results[1]["id"] == 3

    def test_filter_by_currency_eur(self, sample_transactions):
        """Тест фильтрации по EUR."""
        eur_gen = filter_by_currency(sample_transactions, "EUR")
        results = list(eur_gen)
        assert len(results) == 1
        assert results[0]["id"] == 2

    def test_filter_by_currency_not_found(self, sample_transactions):
        """Тест фильтрации по несуществующей валюте."""
        gbp_gen = filter_by_currency(sample_transactions, "GBP")
        results = list(gbp_gen)
        assert len(results) == 0

    def test_filter_by_currency_empty_list(self):
        """Тест фильтрации пустого списка."""
        empty_gen = filter_by_currency([], "USD")
        results = list(empty_gen)
        assert results == []

    def test_filter_by_currency_iterator_behavior(self, sample_transactions):
        """Тест поведения итератора."""
        usd_gen = filter_by_currency(sample_transactions, "USD")
        first = next(usd_gen)
        assert first["id"] == 1
        second = next(usd_gen)
        assert second["id"] == 3


class TestTransactionDescriptions:
    """Тесты для функции transaction_descriptions."""

    def test_transaction_descriptions(self, sample_transactions):
        """Тест получения описаний транзакций."""
        desc_gen = transaction_descriptions(sample_transactions)
        descriptions = list(desc_gen)
        expected = [
            "Перевод организации",
            "Перевод со счета на счет",
            "Перевод с карты на карту",
            "Оплата услуг",
        ]
        assert descriptions == expected

    def test_transaction_descriptions_empty(self):
        """Тест получения описаний из пустого списка."""
        desc_gen = transaction_descriptions([])
        results = list(desc_gen)
        assert results == []

    def test_transaction_descriptions_yield(self, sample_transactions):
        """Тест поочередной выдачи описаний."""
        desc_gen = transaction_descriptions(sample_transactions)
        assert next(desc_gen) == "Перевод организации"
        assert next(desc_gen) == "Перевод со счета на счет"


class TestCardNumberGenerator:
    """Тесты для функции card_number_generator."""

    @pytest.mark.parametrize("start, end, expected", [
        (1, 3, [
            "0000 0000 0000 0001",
            "0000 0000 0000 0002",
            "0000 0000 0000 0003"
        ]),
        (9999999999999998, 9999999999999999, [
            "9999 9999 9999 9998",
            "9999 9999 9999 9999"
        ]),
    ])
    def test_card_number_generator_range(self, start, end, expected):
        """Тест генерации номеров карт в различных диапазонах."""
        results = list(card_number_generator(start, end))
        assert results == expected

    def test_card_number_generator_single(self):
        """Тест генерации одного номера."""
        gen = card_number_generator(1, 1)
        result = list(gen)
        assert result == ["0000 0000 0000 0001"]

    def test_card_number_generator_format(self):
        """Тест правильности формата номера карты."""
        gen = card_number_generator(1234567890123456, 1234567890123456)
        card = next(gen)
        parts = card.split()
        assert len(parts) == 4
        for part in parts:
            assert len(part) == 4
            assert part.isdigit()

    def test_card_number_generator_reverse_range(self):
        """Тест, что при start > end генератор не выдаёт ничего."""
        gen = card_number_generator(5, 1)
        results = list(gen)
        assert results == []
