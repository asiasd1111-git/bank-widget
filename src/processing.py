"""Модуль для обработки данных банковских операций. """

from typing import Any


def filter_by_state(
    data: list[dict[str, Any]], state: str = "EXECUTED"
) -> list[dict[str, Any]]:
    """
    Фильтрует список словарей по значению ключа 'state'.

    Args:
        data: Список словарей с данными об операциях.
        state: Значение статуса для фильтрации (по умолчанию 'EXECUTED').

    Returns:
        Новый список словарей, содержащий только операции с указанным статусом.

    Examples:
        >>> filter_by_state([{'id': 1, 'state': 'EXECUTED'}, {'id': 2, 'state': 'CANCELED'}])
        [{'id': 1, 'state': 'EXECUTED'}]
    """
    return [item for item in data if item.get("state") == state]


def sort_by_date(
    data: list[dict[str, Any]], reverse: bool = True
) -> list[dict[str, Any]]:
    """
    Сортирует список словарей по ключу 'date'.

    Args:
        data: Список словарей с данными об операциях.
        reverse: Порядок сортировки. True (по умолчанию) — убывание,
                 False — возрастание.

    Returns:
        Новый отсортированный список словарей.

    Examples:
        >>> sort_by_date([{'date': '2020-01-01'}, {'date': '2021-01-01'}])
        [{'date': '2021-01-01'}, {'date': '2020-01-01'}]
    """
    # Используем .get для безопасности, если вдруг у словаря нет ключа 'date'
    return sorted(data, key=lambda x: x.get("date", ""), reverse=reverse)
