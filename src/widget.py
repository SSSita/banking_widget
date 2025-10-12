from .masks import get_mask_card_number, get_mask_account


def mask_account_card(account_info: str) -> str:
    """
    Маскирует номер карты или счета в зависимости от типа.

    Args:
        account_info (str): Строка с информацией о карте или счете в формате
                           "Visa Platinum 7000792289606361" или "Счет 73654108430135874305"

    Returns:
        str: Строка с замаскированным номером карты или счета
    """
    # Разделяем строку на части
    parts = account_info.split()

    # Определяем тип (карта или счет)
    if "счет" in account_info.lower() or "Счет" in account_info:
        # Для счета берем последнюю часть как номер счета
        account_number = parts[-1]
        try:
            masked_number = get_mask_account(int(account_number))
            return f"{' '.join(parts[:-1])} {masked_number}"
        except ValueError:
            return account_info
    else:
        # Для карты берем последнюю часть как номер карты
        card_number = parts[-1]
        try:
            masked_number = get_mask_card_number(int(card_number))
            return f"{' '.join(parts[:-1])} {masked_number}"
        except ValueError:
            return account_info


def get_date(date_string: str) -> str:
    """
    Преобразует дату из формата ISO в формат ДД.ММ.ГГГГ.

    Args:
        date_string (str): Дата в формате "2024-03-11T02:26:18.671407"

    Returns:
        str: Дата в формате "11.03.2024"
    """
    # Разделяем дату и время
    date_part = date_string.split('T')[0]

    # Разбиваем на год, месяц и день
    year, month, day = date_part.split('-')

    # Форматируем в нужный вид
    return f"{day}.{month}.{year}"


# Примеры использования для тестирования
if __name__ == "__main__":
    # Тестирование функции mask_account_card
    test_cases = [
        "Visa Platinum 7000792289606361",
        "Maestro 1596837868705199",
        "Счет 73654108430135874305",
        "MasterCard 7158300734726758",
        "Счет 64686473678894779589"
    ]

    for case in test_cases:
        print(f"Вход: {case}")
        print(f"Выход: {mask_account_card(case)}")
        print()

    # Тестирование функции get_date
    date_test = "2024-03-11T02:26:18.671407"
    print(f"Дата вход: {date_test}")
    print(f"Дата выход: {get_date(date_test)}")