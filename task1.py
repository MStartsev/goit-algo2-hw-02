def find_min_max(arr, low, high):
    """
    Знаходить мінімальний та максимальний елементи методом divide-and-conquer.
    """
    # Базовий випадок: 1 елемент
    if low == high:
        return (arr[low], arr[low])

    # Базовий випадок: 2 елементи
    if high == low + 1:
        if arr[low] < arr[high]:
            return (arr[low], arr[high])
        else:
            return (arr[high], arr[low])

    # Divide: ділимо масив навпіл
    mid = (low + high) // 2

    # Conquer: рекурсивно знаходимо min/max у кожній половині
    min1, max1 = find_min_max(arr, low, mid)
    min2, max2 = find_min_max(arr, mid + 1, high)

    # Combine: порівнюємо результати
    overall_min = min(min1, min2)
    overall_max = max(max1, max2)

    return (overall_min, overall_max)


# Тестування
if __name__ == "__main__":
    test_array = [6, 4, 26, 14, 33, 64, 46, 8, 19, 55]

    min_val, max_val = find_min_max(test_array, 0, len(test_array) - 1)

    print(f"Масив: {test_array}")
    print(f"Мінімум: {min_val}")
    print(f"Максимум: {max_val}")
