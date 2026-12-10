from typing import Any


class EmptyStackError(Exception):
    """Ошибка при попытке взять элемент из пустого стека."""


class Stack:
    """Простой стек на базе списка."""

    def __init__(self):
        """Создает пустой стек."""
        self.items = []

    def push(self, item: Any):
        """Добавляет элемент наверх стека."""
        self.items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент."""
        if not self.items:
            raise EmptyStackError("Стек пуст")
        return self.items.pop()

    def peek(self):
        """Возвращает верхний элемент без удаления."""
        if not self.items:
            raise EmptyStackError("Стек пуст")
        return self.items[-1]

    def __len__(self):
        """Возвращает размер стека."""
        return len(self.items)

    def __bool__(self):
        """Возвращает True, если стек не пуст."""
        return len(self.items) > 0