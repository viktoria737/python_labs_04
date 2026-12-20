import pytest

from algo_package.recursive import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize("func", [fibonacci_iterative, fibonacci_recursive])
def test_fibonacci_base_cases(func):
    assert func(0) == 0
    assert func(1) == 1
    assert func(10) == 55

@pytest.mark.parametrize("func", [fibonacci_iterative, fibonacci_recursive])
def test_fibonacci_invalid_input(func):
    with pytest.raises(ValueError):
        func(-1)
    with pytest.raises(ValueError):
        func(3.14)
    with pytest.raises(ValueError):
        func("10")