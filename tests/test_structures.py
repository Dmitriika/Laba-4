import pytest

from algopack.structures import EmptyStackError, Stack


def test_stack_work():
    """Проверяет основные операции стека."""
    stack = Stack()
    assert len(stack) == 0
    assert not stack

    stack.push(1)
    stack.push(2)
    assert len(stack) == 2
    assert bool(stack) is True
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert len(stack) == 0


def test_empty_stack_error():
    """Проверяет исключение при работе с пустым стеком."""
    stack = Stack()
    with pytest.raises(EmptyStackError):
        stack.pop()
    with pytest.raises(EmptyStackError):
        stack.peek()