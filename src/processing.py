"""
Модуль для обработки данных о банковских операциях.
"""

from typing import Dict, List


def filter_by_state(
    operations: List[Dict], state: str = "EXECUTED"
) -> List[Dict]:
    """
    Фильтрует список операций по состоянию.

    Args:
        operations: Список операций
        state: Состояние для фильтрации

    Returns:
        Отфильтрованный список операций
    """
    filtered_operations = []
    for operation in operations:
        if operation.get("state") == state:
            filtered_operations.append(operation)
    return filtered_operations


def sort_by_date(
    operations: List[Dict], reverse: bool = True
) -> List[Dict]:
    """
    Сортирует список операций по дате.

    Args:
        operations: Список операций
        reverse: Порядок сортировки

    Returns:
        Отсортированный список операций
    """
    return sorted(operations, key=lambda x: x["date"], reverse=reverse)


# Исключаем этот блок из покрытия тестами
if __name__ == "__main__":  # pragma: no cover
    test_operations = [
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
    ]

    print("Фильтрация по EXECUTED:")
    executed = filter_by_state(test_operations)
    for op in executed:
        print(op)

    print("\nФильтрация по CANCELED:")
    canceled = filter_by_state(test_operations, "CANCELED")
    for op in canceled:
        print(op)

    print("\nСортировка по убыванию:")
    sorted_ops = sort_by_date(test_operations)
    for op in sorted_ops:
        print(op)

    print("\nСортировка по возрастанию:")
    sorted_asc = sort_by_date(test_operations, False)
    for op in sorted_asc:
        print(op)
