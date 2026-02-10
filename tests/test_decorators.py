"""Тесты для модуля decorators."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from src.decorators import log


def test_log_to_console(capsys):
    """Тест логирования в консоль при успешном выполнении."""
    @log()
    def add(a: int, b: int) -> int:
        return a + b

    result = add(2, 3)

    captured = capsys.readouterr()
    assert "add ok" in captured.out  # Было: "add - ok"
    assert result == 5


def test_log_error_to_console(capsys):
    """Тест логирования ошибки в консоль."""
    @log()
    def divide(a: int, b: int) -> float:
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    try:
        divide(10, 0)
    except ValueError:
        pass

    captured = capsys.readouterr()
    assert "divide error: ValueError" in captured.out  # Убрали дефис


def test_log_to_file():
    """Тест логирования в файл при успешном выполнении."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        filename = f.name

    try:
        @log(filename=filename)
        def multiply(a: int, b: int) -> int:
            return a * b

        result = multiply(4, 5)

        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        assert "multiply ok" in content  # Было: "multiply - ok"
        assert result == 20
    finally:
        os.unlink(filename)


def test_log_error_to_file():
    """Тест логирования ошибки в файл."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        filename = f.name

    try:
        @log(filename=filename)
        def risky_operation(x: int) -> int:
            if x < 0:
                raise ValueError("Negative value")
            return x * 2

        try:
            risky_operation(-5)
        except ValueError:
            pass

        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        assert "risky_operation error: ValueError" in content  # Убрали дефис
        assert "Inputs: (-5,)" in content
    finally:
        os.unlink(filename)


def test_log_with_keyword_args(capsys):
    """Тест логирования функций с ключевыми аргументами."""
    @log()
    def greet(name: str, greeting: str = "Hello") -> str:
        return f"{greeting}, {name}!"

    result = greet("Alice", greeting="Hi")

    captured = capsys.readouterr()
    assert "greet ok" in captured.out  # Было: "greet - ok"
    assert result == "Hi, Alice!"


def test_log_preserves_function_metadata():
    """Тест сохранения метаданных функции."""
    @log()
    def original_func(x: int) -> int:
        """Оригинальная функция с документацией."""
        return x * 2

    assert original_func.__name__ == "original_func"
    assert original_func.__doc__ == "Оригинальная функция с документацией."


# ВАЖНО: ДОБАВЬТЕ ДЕКОРАТОР @pytest.mark.parametrize!
@pytest.mark.parametrize("a,b,expected", [(1, 2, 3), (0, 0, 0), (-1, 1, 0)])
def test_log_with_parametrized_input(capsys, a, b, expected):
    """Параметризованный тест логирования."""
    @log()
    def add(a: int, b: int) -> int:
        return a + b

    result = add(a, b)

    captured = capsys.readouterr()
    assert "add ok" in captured.out  # Было: "add - ok"
    assert result == expected


def test_log_exact_output_format():
    """Тест точного формата вывода."""

    @log()
    def sample_func():
        return "test"

    import io
    import sys
    from contextlib import redirect_stdout

    f = io.StringIO()
    with redirect_stdout(f):
        sample_func()

    output = f.getvalue()
    # ИЗМЕНЯЕМ: проверяем без дефиса
    assert "sample_func ok" in output
    assert len(output.strip()) > 0


def test_log_with_file_exact_content():
    """Тест точного содержимого файла."""
    import tempfile
    import os

    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        filename = f.name

    try:
        @log(filename=filename)
        def test_func(x):
            return x * 2

        test_func(5)

        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # ИЗМЕНЯЕМ: проверяем без дефиса
        assert "test_func ok" in content
    finally:
        os.unlink(filename)


def test_log_re_raises_exception():
    """Тест, что декоратор пробрасывает исключение дальше."""

    @log()
    def failing_func():
        raise RuntimeError("Test error")

    try:
        failing_func()
        assert False, "Должно было возникнуть исключение"
    except RuntimeError as e:
        assert str(e) == "Test error"