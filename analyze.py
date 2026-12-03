import csv
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def main():
    directory = Path("results")
    groups = defaultdict(list)
    configurations = set()

    for path in sorted(directory.glob("timings-*.csv")):
        with open(path, newline="") as file:
            for row in csv.DictReader(file):
                cores = int(row["cores"])

                configurations.add((
                    int(row["n"]),
                    int(row["chunks"])
                ))

                groups[cores].append(row)

    if len(configurations) != 1:
        raise ValueError("Use one fixed problem configuration")

    if 1 not in groups or len(groups) < 5:
        raise ValueError("Five core counts including 1 are required")

    for cores, rows in groups.items():
        if len(rows) < 3:
            raise ValueError(f"Not enough trials for {cores} cores")

    baseline = groups[1]

    serial_time = statistics.mean(
        float(row["total_seconds"])
        for row in baseline
    )

    compute_time = statistics.mean(
        float(row["compute_seconds"])
        for row in baseline
    )

    parallel_fraction = compute_time / serial_time

    summary = []

    for cores in sorted(groups):
        times = [
            float(row["total_seconds"])
            for row in groups[cores]
        ]

        mean_time = statistics.mean(times)
        std_dev = statistics.stdev(times)

        speedup = serial_time / mean_time
        efficiency = speedup / cores

        amdahl = 1 / (
            (1 - parallel_fraction)
            + parallel_fraction / cores
        )

        summary.append({
            "cores": cores,
            "trials": len(times),
            "mean_seconds": mean_time,
            "std_seconds": std_dev,
            "speedup": speedup,
            "efficiency": efficiency,
            "amdahl_speedup": amdahl
        })

    with open(
        directory / "summary.csv", "w", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(summary[0].keys())
        )

        writer.writeheader()
        writer.writerows(summary)

    cores = [row["cores"] for row in summary]
    speedups = [row["speedup"] for row in summary]
    predictions = [row["amdahl_speedup"] for row in summary]
    efficiencies = [row["efficiency"] * 100 for row in summary]

    # Speedup graph
    plt.figure(figsize=(8, 5))

    plt.plot(cores, cores, "--", label="Ideal Speedup")
    plt.plot(cores, speedups, "o-", label="Measured Speedup")
    plt.plot(cores, predictions, "s-", label="Amdahl Prediction")

    plt.xlabel("CPU Cores")
    plt.ylabel("Speedup")
    plt.title("Parallel Sum of Squares - Speedup")
    plt.xticks(cores)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(directory / "speedup.png", dpi=150)
    plt.close()

    # Efficiency graph
    plt.figure(figsize=(8, 5))

    plt.plot(cores, efficiencies, "o-")
    plt.axhline(100, linestyle="--", label="Ideal Efficiency")

    plt.xlabel("CPU Cores")
    plt.ylabel("Efficiency (%)")
    plt.title("Parallel Efficiency")
    plt.xticks(cores)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(directory / "efficiency.png", dpi=150)
    plt.close()

    # Execution time graph
    plt.figure(figsize=(8, 5))

    plt.errorbar(
        cores,
        [row["mean_seconds"] for row in summary],
        yerr=[row["std_seconds"] for row in summary],
        fmt="o-",
        capsize=5
    )

    plt.xlabel("CPU Cores")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Execution Time by CPU Count")
    plt.xticks(cores)
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(directory / "execution_time.png", dpi=150)
    plt.close()

    print(f"Parallel fraction: {parallel_fraction:.8f}")

    if parallel_fraction < 1:
        maximum = 1 / (1 - parallel_fraction)
        print(f"Theoretical maximum speedup: {maximum:.2f}x")

    for row in summary:
        print(
            f"Cores: {row['cores']}, "
            f"Time: {row['mean_seconds']:.6f}s, "
            f"Speedup: {row['speedup']:.2f}x, "
            f"Efficiency: {row['efficiency']:.2%}"
        )


if __name__ == "__main__":
    main()
