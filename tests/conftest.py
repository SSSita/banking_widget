"""Фикстуры для тестирования."""
import os
import sys
from typing import Dict, List

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture
def sample_card_numbers() -> List[str]:
    """Фикстура с номерами карт для тестирования."""
    return [
        "7000792289606361",
        "1596837868705199",
        "7158300734726758",
        "6831982476737658",
        "8990922113665229",
    ]


@pytest.fixture
def sample_account_numbers() -> List[str]:
    """Фикстура с номерами счетов для тестирования."""
    return [
        "73654108430135874305",
        "64686473678894779589",
        "35383033474447895560",
    ]


@pytest.fixture
def sample_accounts_info() -> List[str]:
    """Фикстура с информацией о картах и счетах."""
    return [
        "Visa Platinum 7000792289606361",
        "Maestro 1596837868705199",
        "MasterCard 7158300734726758",
        "Счет 73654108430135874305",
        "Счет 64686473678894779589",
    ]


@pytest.fixture
def sample_dates() -> List[str]:
    """Фикстура с датами для тестирования."""
    return [
        "2024-03-11T02:26:18.671407",
        "2023-12-31T23:59:59.999999",
        "2022-01-01T00:00:00.000000",
        "2021-06-15T12:30:45.123456",
    ]


@pytest.fixture
def sample_operations() -> List[Dict]:
    """Фикстура с операциями для тестирования."""
    return [
        {
            "id": 41428829,
            "state": "EXECUTED",
            "date": "2019-07-03T18:35:29.512364",
        },
        {
            "id": 939719570,
            "state": "EXECUTED",
            "date": "2018-06-30T02:08:58.425572",
        },
        {
            "id": 594226727,
            "state": "CANCELED",
            "date": "2018-09-12T21:27:25.241689",
        },
        {
            "id": 615064591,
            "state": "CANCELED",
            "date": "2018-10-14T08:21:33.419441",
        },
        {
            "id": 123456789,
            "state": "PENDING",
            "date": "2020-01-01T00:00:00.000000",
        },
        {
            "id": 987654321,
            "state": "EXECUTED",
            "date": "2017-05-20T14:30:00.000000",
        },
    ]


@pytest.fixture
def mixed_operations() -> List[Dict]:
    """Фикстура со смешанными операциями для тестирования."""
    return [
        {"id": 1, "state": "EXECUTED", "date": "2023-01-15"},
        {"id": 2, "state": "CANCELED", "date": "2023-01-10"},
        {"id": 3, "state": "EXECUTED", "date": "2023-01-20"},
        {"id": 4, "state": "CANCELED", "date": "2023-01-05"},
        {"id": 5, "state": "EXECUTED", "date": "2023-01-25"},
    ]
