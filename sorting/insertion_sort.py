import random
import time
import matplotlib.pyplot as plt

sizes = [100, 1000, 2000, 3000]
runs = 5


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


best_times = []
average_times = []
worst_times = []

for size in sizes:

    best = 0
    avg = 0
    worst = 0

    for _ in range(runs):

        # Best Case (Already Sorted)
        arr = list(range(size))

        start = time.perf_counter()
        insertion_sort(arr)
        end = time.perf_counter()

        best += end - start

        # Average Case (Random)
        arr = random.sample(range(size * 10), size)

        start = time.perf_counter()
        insertion_sort(arr)
        end = time.perf_counter()

        avg += end - start

        # Worst Case (Reverse Sorted)
        arr = list(range(size, 0, -1))

        start = time.perf_counter()
        insertion_sort(arr)
        end = time.perf_counter()

        worst += end - start

    best_times.append(best / runs)
    average_times.append(avg / runs)
    worst_times.append(worst / runs)


print("Average Execution Time (100 Runs)\n")

for i in range(len(sizes)):
    print(f"Size = {sizes[i]}")
    print(f"Best Case    : {best_times[i]:.6f} sec")
    print(f"Average Case : {average_times[i]:.6f} sec")
    print(f"Worst Case   : {worst_times[i]:.6f} sec\n")


plt.figure(figsize=(8,5))

plt.plot(sizes, best_times, marker='o', linewidth=2, label='Best Case')
plt.plot(sizes, average_times, marker='s', linewidth=2, label='Average Case')
plt.plot(sizes, worst_times, marker='^', linewidth=2, label='Worst Case')

plt.title("Insertion Sort: Best, Average and Worst Case")
plt.xlabel("Input Size")
plt.ylabel("Average Time (seconds)")
plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig("insertion_sort_cases.png", dpi=300)
plt.show()