"""
Модуль с генераторами для обработки банковских транзакций.
"""


def filter_by_currency(transactions, currency_code):
    """
    Возвращает итератор транзакций в заданной валюте.

    Args:
        transactions: Список транзакций
        currency_code: Код валюты (например, 'USD', 'RUB')

    Yields:
        Словарь транзакции, если валюта операции соответствует заданной
    """
    for transaction in transactions:
        operation_amount = transaction.get("operationAmount", {})
        currency = operation_amount.get("currency", {})
        if currency.get("code") == currency_code:
            yield transaction


def transaction_descriptions(transactions):
    """
    Генератор описаний транзакций.

    Args:
        transactions: Список транзакций

    Yields:
        Описание каждой транзакции
    """
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(start, end):
    """
    Генератор номеров банковских карт в заданном диапазоне.

    Args:
        start: Начальный номер (от 1)
        end: Конечный номер (до 9999 9999 9999 9999)

    Yields:
        Номер карты в формате 'XXXX XXXX XXXX XXXX'
    """
    for number in range(start, end + 1):
        card_str = str(number).zfill(16)
        formatted = (
            f"{card_str[:4]} {card_str[4:8]} {card_str[8:12]} {card_str[12:]}"
        )
        yield formatted
