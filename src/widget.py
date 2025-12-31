from .masks import get_mask_account
from .masks import get_mask_card_number


def mask_account_card(account_info: str) -> str:
    """
    Маскирует номер карты или счета в зависимости от типа.

    Args:
        account_info: Строка с информацией о карте или счете

    Returns:
        Строка с замаскированным номером
    """
    if not account_info:  # Добавьте эту проверку
        return account_info

    parts = account_info.split()

    if "счет" in account_info.lower() or "Счет" in account_info:
        account_number = parts[-1]
        try:
            masked_number = get_mask_account(int(account_number))
            return f"{' '.join(parts[:-1])} {masked_number}"
        except ValueError:
            return account_info
    else:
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
        date_string: Дата в формате ISO

    Returns:
        Дата в формате ДД.ММ.ГГГГ
    """
    date_part = date_string.split("T")[0]
    year, month, day = date_part.split("-")
    return f"{day}.{month}.{year}"


if __name__ == "__main__":  # pragma: no cover
    test_cases = [
        "Visa Platinum 7000792289606361",
        "Maestro 1596837868705199",
        "Счет 73654108430135874305",
        "MasterCard 7158300734726758",
        "Счет 64686473678894779589",
    ]

    for case in test_cases:
        print(f"Вход: {case}")
        print(f"Выход: {mask_account_card(case)}")
        print()

    date_test = "2024-03-11T02:26:18.671407"
    print(f"Дата вход: {date_test}")
    print(f"Дата выход: {get_date(date_test)}")
