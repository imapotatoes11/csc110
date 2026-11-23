def stairs(n: int) -> int:
    if n <= 1:
        return 1
    return stairs(n - 1) + stairs(n - 2)


import time
import matplotlib.pyplot as plt


def stairs(n: int, prev_results={}) -> int:
    if n in prev_results: return prev_results[n]
    if n <= 1:
        return 1
    prev_results[n] = stairs(n - 1) + stairs(n - 2)
    return prev_results[n]

if __name__ == "__main__":
# Test n from 1 to 35 (higher values will take noticeably longer)
    n_values = list(range(1, 100))
    times = []

    for n in n_values:
        start = time.perf_counter()
        stairs(n)
        end = time.perf_counter()
        times.append(end - start)

    plt.figure(figsize=(8, 5))
    plt.plot(n_values, times, marker="o", linestyle="-", color="royalblue")
    plt.title("Runtime of recursive stairs(n)")
    plt.xlabel("Input n")
    plt.ylabel("Time (seconds)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()
