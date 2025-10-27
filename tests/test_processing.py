"""Тесты для модуля processing."""
from src.processing import filter_by_state, sort_by_date


def test_filter_by_state_executed():
    """Тест фильтрации по EXECUTED."""
    operations = [
        {'id': 1, 'state': 'EXECUTED'},
        {'id': 2, 'state': 'CANCELED'}
    ]
    result = filter_by_state(operations)
    assert len(result) == 1
    assert result[0]['id'] == 1


def test_filter_by_state_canceled():
    """Тест фильтрации по CANCELED."""
    operations = [
        {'id': 1, 'state': 'EXECUTED'},
        {'id': 2, 'state': 'CANCELED'}
    ]
    result = filter_by_state(operations, 'CANCELED')
    assert len(result) == 1
    assert result[0]['id'] == 2


def test_sort_by_date_desc():
    """Тест сортировки по убыванию."""
    operations = [
        {'id': 1, 'date': '2023-01-01'},
        {'id': 2, 'date': '2023-01-03'},
        {'id': 3, 'date': '2023-01-02'}
    ]
    result = sort_by_date(operations)
    assert result[0]['id'] == 2
    assert result[1]['id'] == 3
    assert result[2]['id'] == 1


def test_sort_by_date_asc():
    """Тест сортировки по возрастанию."""
    operations = [
        {'id': 1, 'date': '2023-01-01'},
        {'id': 2, 'date': '2023-01-03'},
        {'id': 3, 'date': '2023-01-02'}
    ]
    result = sort_by_date(operations, False)
    assert result[0]['id'] == 1
    assert result[1]['id'] == 3
    assert result[2]['id'] == 2
