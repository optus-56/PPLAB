import random
import time
import matplotlib.pyplot as plt
import sys

sys.setrecursionlimit(10000)

sizes = [100, 1000, 2000, 3000]
runs = 5

# ---------------- Quick Sort ----------------
def quick_sort(arr):
    arr = arr.copy()
    quick(arr, 0, len(arr) - 1)
    return arr


def quick(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick(arr, low, p - 1)
        quick(arr, p + 1, high)


def partition(arr, low, high):
    pivot = arr[low]      # First element as pivot
    i = low + 1
    j = high

    while True:

        while i <= high and arr[i] <= pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    arr[low], arr[j] = arr[j], arr[low]
    return j


best_times = []
average_times = []
worst_times = []

for size in sizes:

    best_total = 0
    average_total = 0
    worst_total = 0

    for _ in range(runs):

        # Best Case (Random)
        best = random.sample(range(size * 10), size)

        start = time.perf_counter()
        quick_sort(best)
        end = time.perf_counter()

        best_total += end - start

        # Average Case (Random)
        average = random.sample(range(size * 20), size)

        start = time.perf_counter()
        quick_sort(average)
        end = time.perf_counter()

        average_total += end - start

        # Worst Case (Already Sorted)
        worst = list(range(size))

        start = time.perf_counter()
        quick_sort(worst)
        end = time.perf_counter()

        worst_total += end - start

    best_times.append(best_total / runs)
    average_times.append(average_total / runs)
    worst_times.append(worst_total / runs)

# Print Results
print("\nQuick Sort (Average of 5 Runs)\n")

for i in range(len(sizes)):
    print(f"Input Size: {sizes[i]}")
    print(f"Best Case    : {best_times[i]:.6f} sec")
    print(f"Average Case : {average_times[i]:.6f} sec")
    print(f"Worst Case   : {worst_times[i]:.6f} sec\n")

# Plot Graph
plt.figure(figsize=(8, 5))

plt.plot(sizes, best_times, marker='o', linewidth=2, label='Best Case')
plt.plot(sizes, average_times, marker='s', linewidth=2, label='Average Case')
plt.plot(sizes, worst_times, marker='^', linewidth=2, label='Worst Case')

plt.title("Quick Sort: Best, Average and Worst Case")
plt.xlabel("Input Size")
plt.ylabel("Average Time (seconds)")
plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig("quick_sort_cases.png", dpi=300)
plt.show()