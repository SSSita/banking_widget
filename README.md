# Банковский виджет операций клиента

Проект предназначен для обработки и отображения банковских операций клиента.

## Функциональность

### Модуль `masks`
- `get_mask_card_number(card_number: int) -> str` - маскирует номер карты
- `get_mask_account(account_number: int) -> str` - маскирует номер счета

### Модуль `widget`
- `mask_account_card(account_info: str) -> str` - маскирует номер карты или счета в строке
- `get_date(date_string: str) -> str` - преобразует дату из ISO в формат ДД.ММ.ГГГГ

### Модуль `processing`
- `filter_by_state(operations: List[Dict], state: str) -> List[Dict]` - фильтрует операции по состоянию
- `sort_by_date(operations: List[Dict], reverse: bool) -> List[Dict]` - сортирует операции по дате

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/ваш-username/название-репозитория.git

## Тестирование

Для запуска тестов используйте:
```bash
pytest tests/