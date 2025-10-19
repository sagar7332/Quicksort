# Deterministic Quicksort Implementation

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quicksort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quicksort(arr, low, pi - 1)
        quicksort(arr, pi + 1, high)


if __name__ == "__main__":
    import random, time

    data = [random.randint(0, 10000) for _ in range(10000)]
    start = time.perf_counter()
    quicksort(data, 0, len(data) - 1)
    end = time.perf_counter()
    print(f"Sorted {len(data)} elements using deterministic Quicksort in {end - start:.6f} seconds.")
