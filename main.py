import argparse
import csv
import os
import time
from pathlib import Path

from calculations import (
    create_chunks,
    calculate_serial,
    calculate_parallel,
    expected_result
)


N = 100_000_000
CHUNK_COUNT = 64
TRIALS = 3


def benchmark(n, cores, chunk_count):
    total_start = time.perf_counter()

    # Setup
    start = time.perf_counter()
    chunks = create_chunks(n, chunk_count)
    setup_time = time.perf_counter() - start

    # Computation
    start = time.perf_counter()

    if cores == 1:
        partial_results = calculate_serial(chunks)
    else:
        partial_results = calculate_parallel(
            chunks, cores
        )

    compute_time = time.perf_counter() - start

    # Reduction
    start = time.perf_counter()
    result = sum(partial_results)
    reduction_time = time.perf_counter() - start

    total_time = time.perf_counter() - total_start

    # Verification (outside timed region)
    if result != expected_result(n):
        raise ValueError("Incorrect calculation result")

    return {
        "n": n,
        "cores": cores,
        "chunks": chunk_count,
        "result": result,
        "setup_seconds": setup_time,
        "compute_seconds": compute_time,
        "reduction_seconds": reduction_time,
        "total_seconds": total_time
    }


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--cores", type=int, default=1)
    parser.add_argument("--n", type=int, default=N)
    parser.add_argument("--chunks", type=int, default=CHUNK_COUNT)
    parser.add_argument("--trials", type=int, default=TRIALS)

    args = parser.parse_args()

    if args.cores < 1 or args.trials < 1:
        parser.error("cores and trials must be positive")

    allocated = os.environ.get("SLURM_CPUS_PER_TASK")

    if allocated and args.cores > int(allocated):
        parser.error("Requested cores exceed SLURM allocation")

    job_id = os.environ.get("SLURM_JOB_ID", "local")
    results = []

    for trial in range(1, args.trials + 1):
        result = benchmark(
            args.n,
            args.cores,
            args.chunks
        )

        result["trial"] = trial
        result["job_id"] = job_id

        results.append(result)

        print(
            f"Cores: {args.cores}, "
            f"Trial: {trial}, "
            f"Time: {result['total_seconds']:.6f}s"
        )

    output = Path("results")
    output.mkdir(exist_ok=True)

    filename = output / (
        f"timings-{args.cores}-{job_id}.csv"
    )

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to {filename}")


if __name__ == "__main__":
    main()
