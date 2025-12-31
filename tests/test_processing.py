"""Тесты для модуля processing."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.processing import filter_by_state  # noqa: E402
from src.processing import sort_by_date  # noqa: E402


class TestFilterByState:
    """Тесты для функции filter_by_state."""

    def test_filter_by_state_executed(self):
        """Тест фильтрации по EXECUTED."""
        operations = [
            {"id": 1, "state": "EXECUTED"},
            {"id": 2, "state": "CANCELED"},
        ]
        result = filter_by_state(operations)
        assert len(result) == 1
        assert result[0]["id"] == 1

    def test_filter_by_state_canceled(self):
        """Тест фильтрации по CANCELED."""
        operations = [
            {"id": 1, "state": "EXECUTED"},
            {"id": 2, "state": "CANCELED"},
        ]
        result = filter_by_state(operations, "CANCELED")
        assert len(result) == 1
        assert result[0]["id"] == 2

    def test_filter_by_state_empty_list(self):
        """Тест фильтрации пустого списка."""
        result = filter_by_state([])
        assert result == []

    def test_filter_by_state_no_matching(self):
        """Тест фильтрации, когда нет операций с нужным статусом."""
        operations = [
            {"id": 1, "state": "EXECUTED"},
            {"id": 2, "state": "EXECUTED"},
        ]
        result = filter_by_state(operations, "CANCELED")
        assert result == []

    def test_filter_by_state_different_state(self):
        """Тест фильтрации по произвольному статусу."""
        operations = [
            {"id": 1, "state": "PENDING"},
            {"id": 2, "state": "EXECUTED"},
        ]
        result = filter_by_state(operations, "PENDING")
        assert len(result) == 1
        assert result[0]["id"] == 1


class TestSortByDate:
    """Тесты для функции sort_by_date."""

    def test_sort_by_date_desc(self):
        """Тест сортировки по убыванию."""
        operations = [
            {"id": 1, "date": "2023-01-01"},
            {"id": 2, "date": "2023-01-03"},
            {"id": 3, "date": "2023-01-02"},
        ]
        result = sort_by_date(operations)
        assert result[0]["id"] == 2
        assert result[1]["id"] == 3
        assert result[2]["id"] == 1

    def test_sort_by_date_asc(self):
        """Тест сортировки по возрастанию."""
        operations = [
            {"id": 1, "date": "2023-01-01"},
            {"id": 2, "date": "2023-01-03"},
            {"id": 3, "date": "2023-01-02"},
        ]
        result = sort_by_date(operations, False)
        assert result[0]["id"] == 1
        assert result[1]["id"] == 3
        assert result[2]["id"] == 2

    def test_sort_by_date_empty_list(self):
        """Тест сортировки пустого списка."""
        result = sort_by_date([])
        assert result == []

    def test_sort_by_date_single_element(self):
        """Тест сортировки списка с одним элементом."""
        operations = [{"id": 1, "date": "2023-01-01"}]
        result = sort_by_date(operations)
        assert result == operations
        result = sort_by_date(operations, False)
        assert result == operations

    def test_sort_by_date_same_dates(self):
        """Тест сортировки с одинаковыми датами."""
        operations = [
            {"id": 1, "date": "2023-01-01"},
            {"id": 2, "date": "2023-01-01"},
            {"id": 3, "date": "2023-01-01"},
        ]
        result = sort_by_date(operations)
        assert [op["id"] for op in result] == [1, 2, 3]
