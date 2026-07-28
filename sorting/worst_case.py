import matplotlib.pyplot as plt
import math

# Input sizes
sizes = list(range(1000, 10001, 1000))  # 1000, 2000, ..., 10000

selection = [n**2 for n in sizes]
insertion = [n**2 for n in sizes]
quick = [n**2 for n in sizes]          # Worst case
merge = [n * math.log2(n) for n in sizes]
heap = [n * math.log2(n) for n in sizes]

plt.figure(figsize=(10, 6))

plt.plot(sizes, selection, marker='o', label='Selection Sort')
plt.plot(sizes, insertion, marker='s', label='Insertion Sort')
plt.plot(sizes, quick, marker='^', label='Quick Sort')
plt.plot(sizes, merge, marker='D', label='Merge Sort')
plt.plot(sizes, heap, marker='x', label='Heap Sort')

plt.title("Worst Case Time Complexity Comparison")
plt.xlabel("Input Size (n)")
plt.ylabel("Relative Cost")
plt.xticks(sizes)
plt.grid(True)
plt.legend()

plt.savefig("worst_cases.png", dpi=300)
plt.tight_layout()
plt.show()