from collections import deque


class EmptyQueueError(Exception):
    """Вызывается при операции с пустой очередью."""


class Queue:

    def __init__(self):
        self._items = deque()

    def add(self, item):
        self._items.append(item)

    def extract(self):
        if self.is_empty():
            raise EmptyQueueError("Невозможно извлечь элемент из пустой очереди.")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise EmptyQueueError("Невозможно просмотреть элемент в пустой очереди.")
        return self._items[0]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return not self.is_empty()