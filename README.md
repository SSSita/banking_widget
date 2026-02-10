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

# Banking Widget Project

## 📦 Новый функционал (11.2): Декоратор логирования

### Модуль `src/decorators.py`

Добавлен декоратор `log` для автоматического логирования работы функций.

#### Особенности:
- Логирует начало и конец выполнения функции
- Записывает результаты выполнения или информацию об ошибках
- Поддерживает запись как в файл, так и в консоль

#### Использование:
```python
from src.decorators import log

# Логирование в консоль
@log()
def my_function(x, y):
    return x + y

# Логирование в файл
@log(filename="operations.log")
def another_function(a, b):
    return a * b

Формат логов:
При успешном выполнении: [timestamp] - function_name - ok

При ошибке: [timestamp] - function_name - error: ErrorType. Inputs: args, kwargs

Тестирование
Добавлены тесты для декоратора в tests/test_decorators.py, покрывающие:

Логирование в консоль
Логирование в файл
Обработку ошибок
Параметризованные тесты