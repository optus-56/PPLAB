import random
import itertools
import time
import matplotlib.pyplot as plt

# ---------------- Generate Random Activities ----------------
def generate_activities(n):
    activities = []
    for _ in range(n):
        start = random.randint(0, 90)
        finish = start + random.randint(1, 10)
        activities.append((start, finish))
    return activities


# ---------------- Brute Force Algorithm ----------------
def brute_force_activity_selection(activities):
    best = []

    for r in range(len(activities) + 1):
        for subset in itertools.combinations(activities, r):
            subset = sorted(subset, key=lambda x: x[1])

            valid = True
            for i in range(1, len(subset)):
                if subset[i][0] < subset[i - 1][1]:
                    valid = False
                    break

            if valid and len(subset) > len(best):
                best = list(subset)

    return best


# ---------------- Greedy Algorithm ----------------
def greedy_activity_selection(activities):
    activities = sorted(activities, key=lambda x: x[1])

    selected = []
    last_finish = -1

    for activity in activities:
        if activity[0] >= last_finish:
            selected.append(activity)
            last_finish = activity[1]

    return selected


# ---------------- Experiment ----------------

# More points for a smoother graph
sizes = list(range(5, 31))

# Number of runs for averaging
RUNS = 5

brute_times = []
greedy_times = []

print("Running experiments...")

for n in sizes:
    brute_total = 0
    greedy_total = 0

    for _ in range(RUNS):
        activities = generate_activities(n)

        # Brute force is only feasible for <=20 activities
        if n <= 20:
            start = time.perf_counter()
            brute_force_activity_selection(activities)
            brute_total += time.perf_counter() - start

        start = time.perf_counter()
        greedy_activity_selection(activities)
        greedy_total += time.perf_counter() - start

    if n <= 20:
        brute_times.append(brute_total / RUNS)
    else:
        brute_times.append(None)

    greedy_times.append(greedy_total / RUNS)

# ---------------- Print Results ----------------

print("\nAverage Execution Time")
print("-------------------------------------------")
print("Activities\tBrute Force\tGreedy")

for i in range(len(sizes)):
    if brute_times[i] is None:
        brute = "Skipped"
    else:
        brute = f"{brute_times[i]:.8f}"

    print(f"{sizes[i]:2}\t\t{brute}\t{greedy_times[i]:.8f}")

# ---------------- Plot ----------------

plt.figure(figsize=(10, 6))

valid_sizes = [sizes[i] for i in range(len(sizes)) if brute_times[i] is not None]
valid_brute = [t for t in brute_times if t is not None]

plt.plot(
    valid_sizes,
    valid_brute,
    linewidth=2.5,
    marker='o',
    markersize=4,
    label='Brute Force'
)

plt.plot(
    sizes,
    greedy_times,
    linewidth=2.5,
    marker='s',
    markersize=4,
    label='Greedy'
)

plt.xlabel("Number of Activities")
plt.ylabel("Average Execution Time (seconds)")
plt.title("Activity Selection Problem: Brute Force vs Greedy")
plt.grid(True, linestyle="--", alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()