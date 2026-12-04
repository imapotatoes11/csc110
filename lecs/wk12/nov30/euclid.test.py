import math
import random
import time
import matplotlib.pyplot as plt


def gcd_euclid_rec(a: int, b: int) -> int:
    if b == 0:
        return a
    return gcd_euclid_rec(b, a % b)


def benchmark_gcd(n_values, trials=2000):
    actual_times = []
    for n in n_values:
        # Pre-generate random pairs (a, b) in [1, n] so RNG time isn't measured
        pairs = [(random.randint(1, n), random.randint(1, n)) for _ in range(trials)]

        start = time.perf_counter()
        for a, b in pairs:
            gcd_euclid_rec(a, b)
        elapsed = (time.perf_counter() - start) / trials

        actual_times.append(elapsed * 1e6)  # microseconds (µs)
    return actual_times


if __name__ == "__main__":
    # Exponentially spaced n values so the log(n) curve is clearly visible
    n_values = sorted(set(int(1.5**k) for k in range(4, 38)))
    actual_times = benchmark_gcd(n_values, trials=2000)

    # Fit theoretical O(log2(n)) curve: T(n) = c * log2(n)
    log_vals = [math.log2(n) for n in n_values]
    c = sum(t * lv for t, lv in zip(actual_times, log_vals)) / sum(
        lv**2 for lv in log_vals
    )
    theoretical_times = [c * lv for lv in log_vals]

    # Plot
    plt.figure(figsize=(9, 5))
    plt.plot(
        n_values,
        actual_times,
        "o-",
        markersize=4,
        label="Actual Time (gcd_euclid_rec)",
    )
    plt.plot(
        n_values,
        theoretical_times,
        "--",
        linewidth=2,
        label=f"Theoretical O(log₂ n)  [{c:.3f}·log₂(n)]",
    )

    plt.title("Time Complexity of gcd_euclid_rec: Actual vs. Theoretical O(log n)")
    plt.xlabel("Input size n (max value of a, b)")
    plt.ylabel("Average Time per Call (µs)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()