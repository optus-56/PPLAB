import time
import matplotlib.pyplot as plt

# -----------------------------
# Recursive Fibonacci (Non-DP)
# -----------------------------
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

# -----------------------------
# Dynamic Programming (Tabulation)
# -----------------------------
def fib_dp(n):
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

# -----------------------------
# Measure Execution Time
# -----------------------------
def measure(func, n):
    start = time.perf_counter()
    func(n)
    end = time.perf_counter()
    return end - start

# Values of n
n_values = list(range(1, 36))

recursive_times = []
dp_times = []

print("Measuring execution times...")

for n in n_values:
    recursive_times.append(measure(fib_recursive, n))
    dp_times.append(measure(fib_dp, n))

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(10,6))

plt.plot(n_values, recursive_times,
         marker='o',
         linewidth=2,
         label='Recursive (Non-DP)')

plt.plot(n_values, dp_times,
         marker='s',
         linewidth=2,
         label='Dynamic Programming')

plt.title("Recursive vs Dynamic Programming Fibonacci")
plt.xlabel("n")
plt.ylabel("Execution Time (seconds)")
plt.grid(True)
plt.legend()

plt.savefig("fibonacci.png", dpi=300)
plt.tight_layout()
plt.show()