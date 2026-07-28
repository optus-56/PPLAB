import random
import time
import matplotlib.pyplot as plt

# Generate 30,000 random numbers
numbers = [random.randint(1, 3000) for _ in range(3000)]

sizes = [100, 1000, 2000, 3000]
runs = 5


# ---------------- Selection Sort ----------------
def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if arr[j] < arr[m]:
                m = j
        arr[i], arr[m] = arr[m], arr[i]

    return arr


# ---------------- Insertion Sort ----------------
def insertion_sort(arr):
    arr = arr.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# ---------------- Merge Sort ----------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []

    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ---------------- Heap Sort ----------------
def heapify(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < n and arr[l] > arr[largest]:
        largest = l

    if r < n and arr[r] > arr[largest]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

    return arr


# ---------------- Quick Sort ----------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


algorithms = {
    "Selection": selection_sort,
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Heap": heap_sort,
    "Quick": quick_sort,
}

results = {}

for name, func in algorithms.items():

    averages = []

    print(f"\n{name} Sort")

    for size in sizes:

        total = 0

        for _ in range(runs):

            data = random.sample(numbers, size)

            start = time.perf_counter()
            func(data)
            end = time.perf_counter()

            total += end - start

        avg = total / runs
        averages.append(avg)

        print(f"{size:5d} -> {avg:.6f} sec")

    results[name] = averages


# ---------------- Plot ----------------

plt.figure(figsize=(8,5))

for name, times in results.items():
    plt.plot(sizes, times, marker='o', linewidth=2, label=name)

plt.title("Sorting Algorithm Comparison")
plt.xlabel("Input Size")
plt.ylabel("Average Time (seconds)")
plt.grid(True)
plt.legend()

plt.tight_layout()

# Save graph
plt.savefig("sorting_comparison.png", dpi=300)

plt.show()