# COMPFOR 203 - Project 2

## Overview

This project extends Project 1 by parallelizing the sum of squares calculation using Python's multiprocessing module. The goal is to measure how the number of CPU cores affects execution time, speedup, and efficiency on Great Lakes.

## Setup and Usage

```bash
module load mamba/py3.12
mamba env create -f environment.yml
mamba activate compfor203-project2
```

Submit SLURM jobs:

```bash
mkdir -p logs results

for cores in 1 2 4 8 16
do
    sbatch --cpus-per-task="$cores" run_job.sh
done
```

After all benchmark jobs finish, generate the analysis:

```bash
python analyze.py
```

## Methodology

- Problem size: 100,000,000
- Number of chunks: 64
- CPU cores: 1, 2, 4, 8, 16
- Trials per configuration: 3
- Memory allocation: 1 GB
- Time limit: 10 minutes

All benchmarks were executed as SLURM batch jobs on Great Lakes. Both implementations used the same problem size and chunk boundaries. Execution times were measured using `time.perf_counter()`.

All 15 trials produced the correct result: `333333338333333350000000`.

## Performance Results

Speedup was calculated as the serial execution time divided by the parallel execution time. Efficiency was calculated as speedup divided by the number of cores.

| Cores | Mean Time (s) | Std. Dev. (s) | Speedup | Efficiency |
|---:|---:|---:|---:|---:|
| 1 | 5.3714 | 0.0026 | 1.00x | 100.00% |
| 2 | 2.8200 | 0.0440 | 1.90x | 95.24% |
| 4 | 1.4670 | 0.1404 | 3.66x | 91.54% |
| 8 | 0.9768 | 0.0689 | 5.50x | 68.74% |
| 16 | 0.4472 | 0.0287 | 12.01x | 75.06% |

![Speedup](results/speedup.png)

Execution time decreased as the number of cores increased. With 16 cores, the program achieved a speedup of 12.01x. Efficiency generally decreased as more cores were used, although it improved between 8 and 16 cores.

## CPU-bound vs. Memory-bound

| Cores | SLURM Elapsed | Total CPU Time | MaxRSS |
|---:|---:|---:|---:|
| 1 | 17s | 16.295s | 25.67 MiB |
| 2 | 9s | 16.715s | 40.55 MiB |
| 4 | 6s | 16.498s | 31.25 MiB |
| 8 | 4s | 16.382s | 40.95 MiB |
| 16 | 4s | 16.600s | 57.92 MiB |

The program appears to be CPU-bound because it mainly performs integer calculations, uses relatively little memory, and benefits from additional CPU cores. The single-core job achieved 94.12% CPU efficiency.

The three serial trials took approximately 16.11 seconds, compared to the SLURM elapsed time of 17 seconds. The difference includes program startup and environment activation.

## Amdahl's Law

Amdahl's Law predicts speedup using:

$$
S(p)=\frac{1}{(1-f)+f/p}
$$

The parallel fraction was estimated by dividing the computation time by the total serial execution time.

| Section | Mean Time (s) |
|---|---:|
| Setup | 0.00001765 |
| Computation | 5.37140874 |
| Reduction | 0.00000501 |
| Total | 5.37143325 |

The estimated parallel fraction was 0.99999544, giving a theoretical maximum speedup of 219,225.57x.

| Cores | Predicted Speedup | Measured Speedup |
|---:|---:|---:|
| 1 | 1.00x | 1.00x |
| 2 | 2.00x | 1.90x |
| 4 | 4.00x | 3.66x |
| 8 | 8.00x | 5.50x |
| 16 | 16.00x | 12.01x |

The measured speedup was lower than predicted, likely due to multiprocessing overhead. The theoretical maximum is unrealistic because the program has only 64 chunks and Amdahl's Law does not account for parallel overhead.

## Conclusion

Parallel computing reduced execution time from 5.37 seconds to 0.45 seconds using 16 cores. The results suggest that the program is CPU-bound, but multiprocessing overhead limits its efficiency. Additional trials and different problem sizes could provide a better understanding of its performance.

Raw benchmark data and SLURM logs are available in the `results/` and `logs/` directories.

## AI Assistance

ChatGPT was used to assist with code implementation, data analysis, and documentation. For documentation, it helped organize the README, format the results tables, and revise the English.
