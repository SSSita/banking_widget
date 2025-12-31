"""Тесты для модуля processing."""
import pytest
from src.processing import filter_by_state, sort_by_date


class TestFilterByState:
    """Тесты для функции filter_by_state."""

    def test_filter_by_state_default_executed(
            self, sample_operations: list
    ) -> None:
        """Тест фильтрации по умолчанию (EXECUTED)."""
        result = filter_by_state(sample_operations)
        assert len(result) == 3  # 3 операции со статусом EXECUTED
        for operation in result:
            assert operation['state'] == 'EXECUTED'

    def test_filter_by_state_canceled(
            self, sample_operations: list
    ) -> None:
        """Тест фильтрации по CANCELED."""
        result = filter_by_state(sample_operations, 'CANCELED')
        assert len(result) == 2  # 2 операции со статусом CANCELED
        for operation in result:
            assert operation['state'] == 'CANCELED'

    def test_filter_by_state_pending(
            self, sample_operations: list
    ) -> None:
        """Тест фильтрации по PENDING."""
        result = filter_by_state(sample_operations, 'PENDING')
        assert len(result) == 1  # 1 операция со статусом PENDING
        for operation in result:
            assert operation['state'] == 'PENDING'

    def test_filter_by_state_empty_result(self) -> None:
        """Тест фильтрации когда нет операций с нужным статусом."""
        operations = [
            {'id': 1, 'state': 'EXECUTED'},
            {'id': 2, 'state': 'EXECUTED'},
        ]
        result = filter_by_state(operations, 'CANCELED')
        assert result == []  # пустой список

    def test_filter_by_state_empty_input(self) -> None:
        """Тест фильтрации пустого списка."""
        result = filter_by_state([])
        assert result == []

    @pytest.mark.parametrize("state", [
        'EXECUTED',
        'CANCELED',
        'PENDING',
        'FAILED',
        'UNKNOWN',
    ])
    def test_filter_by_state_various_states(
            self, state: str, mixed_operations: list
    ) -> None:
        """Параметризованный тест для различных статусов."""
        result = filter_by_state(mixed_operations, state)
        for operation in result:
            assert operation['state'] == state

    def test_filter_by_state_no_state_key(self) -> None:
        """Тест фильтрации когда у операции нет ключа 'state'."""
        operations = [
            {'id': 1, 'state': 'EXECUTED'},
            {'id': 2},  # нет ключа 'state'
            {'id': 3, 'state': 'CANCELED'},
        ]
        result = filter_by_state(operations)
        # Должны получить только операцию с 'state': 'EXECUTED'
        assert len(result) == 1
        assert result[0]['id'] == 1


class TestSortByDate:
    """Тесты для функции sort_by_date."""

    def test_sort_by_date_descending_default(
            self, sample_operations: list
    ) -> None:
        """Тест сортировки по умолчанию (по убыванию)."""
        result = sort_by_date(sample_operations)

        # Проверяем что результат отсортирован по убыванию даты
        dates = [op['date'] for op in result]
        assert dates == sorted(dates, reverse=True)

        # Конкретная проверка порядка
        expected_order = [123456789, 41428829, 615064591, 594226727, 939719570, 987654321]
        actual_order = [op['id'] for op in result]
        assert actual_order == expected_order

    def test_sort_by_date_ascending(
            self, sample_operations: list
    ) -> None:
        """Тест сортировки по возрастанию."""
        result = sort_by_date(sample_operations, reverse=False)

        # Проверяем что результат отсортирован по возрастанию даты
        dates = [op['date'] for op in result]
        assert dates == sorted(dates)

        # Конкретная проверка порядка
        expected_order = [987654321, 939719570, 594226727, 615064591, 41428829, 123456789]
        actual_order = [op['id'] for op in result]
        assert actual_order == expected_order

    def test_sort_by_date_same_dates(self) -> None:
        """Тест сортировки с одинаковыми датами."""
        operations = [
            {'id': 1, 'date': '2023-01-01', 'state': 'EXECUTED'},
            {'id': 2, 'date': '2023-01-01', 'state': 'CANCELED'},
            {'id': 3, 'date': '2023-01-01', 'state': 'EXECUTED'},
        ]
        result = sort_by_date(operations)
        # При одинаковых датах порядок должен сохраниться
        # (sorted сохраняет относительный порядок равных элементов)
        assert [op['id'] for op in result] == [1, 2, 3]

    def test_sort_by_date_empty_list(self) -> None:
        """Тест сортировки пустого списка."""
        result = sort_by_date([])
        assert result == []

    def test_sort_by_date_single_element(self) -> None:
        """Тест сортировки списка с одним элементом."""
        operations = [{'id': 1, 'date': '2023-01-01'}]
        result = sort_by_date(operations)
        assert result == operations

    @pytest.mark.parametrize("reverse, expected_first_id", [
        (True, 5),  # по убыванию - самая поздняя дата
        (False, 4),  # по возрастанию - самая ранняя дата
    ])
    def test_sort_by_date_parameterized(
            self, mixed_operations: list, reverse: bool, expected_first_id: int
    ) -> None:
        """Параметризованный тест сортировки."""
        result = sort_by_date(mixed_operations, reverse=reverse)
        assert result[0]['id'] == expected_first_id