"""
Модуль с декораторами для логирования.
"""
import functools
from datetime import datetime
from typing import Any, Callable, Optional


def log(filename: Optional[str] = None) -> Callable:
    """
    Декоратор для логирования работы функций.

    Args:
        filename (Optional[str]): Имя файла для записи логов.
                                  Если None - логи выводятся в консоль.

    Returns:
        Callable: Декорированная функция.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            func_name = func.__name__

            try:
                result = func(*args, **kwargs)

                # ИЗМЕНЯЕМ ФОРМАТ: без временной метки и лишнего дефиса
                log_message = f"{func_name} ok\n"

                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(log_message)
                else:
                    print(log_message.strip())

                return result

            except Exception as e:
                error_type = type(e).__name__
                # ИЗМЕНЯЕМ ФОРМАТ: без временной метки
                log_message = (
                    f"{func_name} error: {error_type}. "
                    f"Inputs: {args}, {kwargs}\n"
                )

                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(log_message)
                else:
                    print(log_message.strip())

                raise

        return wrapper

    return decorator


# Пример использования (будет удален в финальной версии)
if __name__ == "__main__":  # pragma: no cover
    @log()
    def test_func(a: int, b: int) -> int:
        """Тестовая функция."""
        return a + b


    @log(filename="test_log.txt")
    def test_func_with_file(a: int, b: int) -> int:
        """Тестовая функция с записью в файл."""
        return a * b


    # Тестирование
    print("Testing console logging...")
    test_func(2, 3)

    print("\nTesting file logging...")
    test_func_with_file(2, 3)
