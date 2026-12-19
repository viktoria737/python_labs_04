def insertion_sort(arr: list) -> list:
    if not isinstance(arr, list):
        raise TypeError("Входные дынные должны быть списком.")

    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(arr: list) -> list:
    if not isinstance(arr, list):
        raise TypeError("Входные данные должны быть списком.")

    if len(arr) <= 1:
        return arr.copy()

    def _merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def _sort(sub_arr):
        if len(sub_arr) <= 1:
            return sub_arr
        mid = len(sub_arr) // 2
        left = _sort(sub_arr[:mid])
        right = _sort(sub_arr[mid:])
        return _merge(left, right)

    return _sort(arr.copy())