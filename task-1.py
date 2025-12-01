import timeit
import random
import sys

# Налаштування кодування для виводу кирилиці в Windows <3
sys.stdout.reconfigure(encoding='utf-8')

# Сортування вставками
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

# Сортування злиттям
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged

# Об'єднання K списків (Додаткове завдання)
def merge_k_lists(lists):
    if not lists:
        return []
    lists = [lst for lst in lists if lst]
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]

    mid = len(lists) // 2
    left = merge_k_lists(lists[:mid])
    right = merge_k_lists(lists[mid:])

    return merge(left, right)

# Тестування та порівняння
def test_algorithms():
    print(f"{'Алгоритм':<20} | {'Набір даних':<20} | {'Час (сек)':<15}")
    print("-" * 65)

    sizes = [100, 1000, 5000]
    
    for size in sizes:
        # Генерація даних
        random_data = [random.randint(0, 10000) for _ in range(size)]
        
        datasets = {
            "Random": random_data,
        }

        for data_type, data in datasets.items():
            data_insertion = data.copy()
            data_merge = data.copy()
            data_timsort = data.copy()

            # Insertion Sort (тільки для менших наборів)
            if size <= 5000: 
                t_insertion = timeit.timeit(lambda: insertion_sort(data_insertion), number=1)
                print(f"{'Insertion Sort':<20} | {f'{data_type} ({size})':<20} | {t_insertion:.6f}")
            
            # Merge Sort
            t_merge = timeit.timeit(lambda: merge_sort(data_merge), number=1)
            print(f"{'Merge Sort':<20} | {f'{data_type} ({size})':<20} | {t_merge:.6f}")

            # Timsort (вбудований)
            t_timsort = timeit.timeit(lambda: sorted(data_timsort), number=1)
            print(f"{'Timsort (Built-in)':<20} | {f'{data_type} ({size})':<20} | {t_timsort:.6f}")
            print("-" * 65)

def test_merge_k_lists():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged = merge_k_lists(lists)
    print(f"Результат merge_k_lists: {merged}")
    assert merged == [1, 1, 2, 3, 4, 4, 5, 6]
    print("Тест merge_k_lists пройдено!")

if __name__ == "__main__":
    test_merge_k_lists()
    print("\nПочинаємо порівняння продуктивності...")
    test_algorithms()
