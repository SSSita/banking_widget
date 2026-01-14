# Банковский виджет операций клиента

Проект для обработки банковских операций.

## Модуль `generators` (Домашняя работа 10.3)

Модуль содержит генераторы для обработки банковских транзакций.

### Функции:

#### `filter_by_currency(transactions, currency_code)`
Фильтрует транзакции по валюте операции. Возвращает итератор.

#### `transaction_descriptions(transactions)`
Возвращает описания транзакций по очереди. Использует yield.

#### `card_number_generator(start, end)`
Генерирует номера банковских карт в формате `XXXX XXXX XXXX XXXX`.

### Примеры использования:

```python
from src.generators import filter_by_currency, transaction_descriptions, card_number_generator

# Фильтрация транзакций по USD
usd_transactions = filter_by_currency(transactions, "USD")
for transaction in usd_transactions:
    print(transaction["id"])

# Получение описаний
descriptions = transaction_descriptions(transactions)
for description in descriptions:
    print(description)

# Генерация номеров карт
for card_number in card_number_generator(1, 5):
    print(card_number)

Тестирование:

pytest tests/ -v
pytest --cov=src --cov-report=html
