import pytest

from algo_package.data_structures import EmptyQueueError, Queue


def test_queue_operations():
    q = Queue()
    assert len(q) == 0
    assert not bool(q)

    q.add(1)
    q.add(2)
    assert len(q) == 2
    assert bool(q)
    assert q.peek() == 1

    assert q.extract() == 1
    assert q.extract() == 2
    assert len(q) == 0


def test_queue_empty_exceptions():
    q = Queue()
    with pytest.raises(EmptyQueueError):
        q.extract()
    with pytest.raises(EmptyQueueError):
        q.peek()