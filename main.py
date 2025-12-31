"""
Основной файл для демонстрации работы всех модулей.
"""

from src.processing import filter_by_state, sort_by_date
from src.widget import get_date, mask_account_card


def main():
    """Демонстрация работы функций."""
    print("=== Демонстрация работы mask_account_card ===")

    test_data = [
        "Maestro 1596837868705199",
        "Счет 64686473678894779589",
        "MasterCard 7158300734726758",
        "Счет 35383033474447895560",
        "Visa Classic 6831982476737658",
        "Visa Platinum 8990922113665229",
        "Visa Gold 5999414228426353",
        "Счет 73654108430135874305"
    ]

    for data in test_data:
        result = mask_account_card(data)
        print(f"{data} -> {result}")

    print("\n=== Демонстрация работы get_date ===")
    date_example = "2024-03-11T02:26:18.671407"
    formatted_date = get_date(date_example)
    print(f"{date_example} -> {formatted_date}")


if __name__ == "__main__":
    main()