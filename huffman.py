import heapq
import itertools
import time
import matplotlib.pyplot as plt

# -----------------------------
# Greedy Huffman
# -----------------------------
def greedy_huffman_cost(freqs):
    heap = freqs[:]
    heapq.heapify(heap)
    cost = 0

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        s = a + b
        cost += s
        heapq.heappush(heap, s)

    return cost


# -----------------------------
# Brute Force Huffman
# -----------------------------
def brute_force_cost(freqs):

    if len(freqs) == 1:
        return 0

    best = float("inf")

    for i, j in itertools.combinations(range(len(freqs)), 2):
        merged = freqs[i] + freqs[j]

        remaining = [
            freqs[k]
            for k in range(len(freqs))
            if k != i and k != j
        ]
        remaining.append(merged)

        total = merged + brute_force_cost(remaining)

        best = min(best, total)

    return best


# -----------------------------
# Timing Function
# -----------------------------
def measure(func, freqs):
    start = time.perf_counter()
    result = func(freqs)
    end = time.perf_counter()
    return result, end - start


# -----------------------------
# Test Data
# -----------------------------
sizes = [2, 3, 4, 5, 6, 7]

greedy_times = []
brute_times = []

for n in sizes:

    frequencies = list(range(1, n + 1))

    _, t1 = measure(greedy_huffman_cost, frequencies)
    _, t2 = measure(brute_force_cost, frequencies)

    greedy_times.append(t1)
    brute_times.append(t2)

    print(f"{n} symbols")
    print(" Greedy Cost :", greedy_huffman_cost(frequencies))
    print(" Brute Cost  :", brute_force_cost(frequencies))
    print()


# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(10,6))

plt.plot(
    sizes,
    greedy_times,
    marker='o',
    linewidth=2,
    label="Greedy Huffman"
)

plt.plot(
    sizes,
    brute_times,
    marker='s',
    linewidth=2,
    label="Brute Force"
)

plt.title("Greedy vs Brute Force Huffman")
plt.xlabel("Number of Symbols")
plt.ylabel("Execution Time (seconds)")
plt.grid(True)
plt.legend()

plt.savefig("huffman.png", dpi=300)
plt.tight_layout()
plt.show()