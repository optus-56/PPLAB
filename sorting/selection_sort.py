import random
import time
import matplotlib.pyplot as plt

sizes = [100, 1000, 2000, 3000]
runs = 5

# ---------------- Selection Sort ----------------
def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

best_times = []
average_times = []
worst_times = []

for size in sizes:

    best_total = 0
    average_total = 0
    worst_total = 0

    for _ in range(runs):

        # Best Case (Already Sorted)
        best = list(range(size))

        start = time.perf_counter()
        selection_sort(best)
        end = time.perf_counter()

        best_total += end - start

        # Average Case (Random)
        average = random.sample(range(size * 10), size)

        start = time.perf_counter()
        selection_sort(average)
        end = time.perf_counter()

        average_total += end - start

        # Worst Case (Reverse Sorted)
        worst = list(range(size, 0, -1))

        start = time.perf_counter()
        selection_sort(worst)
        end = time.perf_counter()

        worst_total += end - start

    best_times.append(best_total / runs)
    average_times.append(average_total / runs)
    worst_times.append(worst_total / runs)

# Print Results
print("\nSelection Sort (Average of 100 Runs)\n")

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

plt.title("Selection Sort: Best, Average and Worst Case")
plt.xlabel("Input Size")
plt.ylabel("Average Time (seconds)")
plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig("selection_sort_cases.png", dpi=300)
plt.show()