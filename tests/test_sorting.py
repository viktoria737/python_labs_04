import pytest

from algo_package.sorting import insertion_sort, merge_sort


@pytest.mark.parametrize("sort_func", [insertion_sort, merge_sort])
def test_sorting_empty_and_single(sort_func):
    assert sort_func([]) == []
    assert sort_func([1]) == [1]

@pytest.mark.parametrize("sort_func", [insertion_sort, merge_sort])
def test_sorting_standard_cases(sort_func):
    assert sort_func([3, 1, 2]) == [1, 2, 3]
    assert sort_func([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5] # Обратный
    assert sort_func([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5] # Уже отсортирован
    assert sort_func([2, 2, 1, 1, 3, 3]) == [1, 1, 2, 2, 3, 3] # Дубликаты
    assert sort_func([-5, 0, 3, -1, 2]) == [-5, -1, 0, 2, 3] # Отрицательные

@pytest.mark.parametrize("sort_func", [insertion_sort, merge_sort])
def test_sorting_does_not_mutate_input(sort_func):
    original = [3, 1, 2]
    _ = sort_func(original)
    assert original == [3, 1, 2]

@pytest.mark.parametrize("sort_func", [insertion_sort, merge_sort])
def test_sorting_invalid_type(sort_func):
    with pytest.raises(TypeError):
        sort_func("not a list")
    with pytest.raises(TypeError):
        sort_func((1, 2, 3))