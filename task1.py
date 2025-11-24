def find_min_max(arr):
    # Базовий випадок 1: якщо один елемент
    if len(arr) == 1:
        return arr[0], arr[0]

    # Базовий випадок 2: якщо два елементи
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))

    # Рекурсія: ділимо масив навпіл
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # Об'єднуємо результати
    return (min(left_min, right_min), max(left_max, right_max))


# Приклад використання
arr = [5, 2, 9, -1, 7, 0, 11]
result = find_min_max(arr)
print(result)  # (-1, 11)
