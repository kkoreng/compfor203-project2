# COMPFOR 203 - Project 2

## Overview

This project extends Project 1 by implementing parallel computing for the sum of squares calculation using Python's multiprocessing module. The goal is to analyze how the number of CPU cores affects execution time, speedup, and efficiency on Great Lakes.

Both serial and parallel implementations perform the same calculation using fixed chunks.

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

## Methodology

- Problem size: 100,000,000
- Number of chunks: 64
- CPU cores: 1, 2, 4, 8, 16
- Trials per configuration: 3
- Memory allocation: 1 GB
- Time limit: 10 minutes

All benchmarks were executed as SLURM batch jobs on Great Lakes. The problem size and chunk boundaries remained constant. Execution times were measured using `time.perf_counter()`, and the results were verified using the sum of squares formula.

## Performance Results

Speedup and parallel efficiency were calculated using:

$$
S(p)=\frac{T_1}{T_p}
$$

$$
E(p)=\frac{S(p)}{p}
$$

| Cores | Mean Time (s) | Std. Dev. (s) | Speedup | Efficiency |
|---:|---:|---:|---:|---:|
| 1 | 5.3714 | 0.0026 | 1.00x | 100.00% |
| 2 | 2.8200 | 0.0440 | 1.90x | 95.24% |
| 4 | 1.4670 | 0.1404 | 3.66x | 91.54% |
| 8 | 0.9768 | 0.0689 | 5.50x | 68.74% |
| 16 | 0.4472 | 0.0287 | 12.01x | 75.06% |

![Execution Time](results/execution_time.png)

![Speedup](results/speedup.png)

![Efficiency](results/efficiency.png)

Execution time decreased from 5.37 seconds to 0.45 seconds, achieving a maximum speedup of 12.01x. Parallel efficiency generally decreased as the number of cores increased, although it improved between 8 and 16 cores. This may be due to differences in compute nodes or system load.

## CPU-bound vs. Memory-bound

| Cores | SLURM Elapsed | Total CPU Time | MaxRSS |
|---:|---:|---:|---:|
| 1 | 17s | 16.295s | 25.67 MiB |
| 2 | 9s | 16.715s | 40.55 MiB |
| 4 | 6s | 16.498s | 31.25 MiB |
| 8 | 4s | 16.382s | 40.95 MiB |
| 16 | 4s | 16.600s | 57.92 MiB |

The results suggest that the program is CPU-bound. The single-core job achieved 94.12% CPU efficiency, and total CPU time remained nearly constant across configurations. Memory usage was relatively low, and the algorithm mainly performs integer multiplication and addition.

The three serial trials took approximately 16.11 seconds in total, which is consistent with the SLURM elapsed time of 17 seconds. The difference includes environment activation and program startup.

## Amdahl's Law

Amdahl's Law predicts speedup using:

$$
S(p)=\frac{1}{(1-f)+f/p}
$$

The parallel fraction was estimated from the measured serial execution times.

| Section | Mean Time (s) |
|---|---:|
| Setup | 0.00001765 |
| Computation | 5.37140874 |
| Reduction | 0.00000501 |
| Total | 5.37143325 |

The estimated parallel fraction was 0.99999544, resulting in a theoretical maximum speedup of approximately 219,225.57x.

| Cores | Predicted Speedup | Measured Speedup |
|---:|---:|---:|
| 1 | 1.00x | 1.00x |
| 2 | 2.00x | 1.90x |
| 4 | 4.00x | 3.66x |
| 8 | 8.00x | 5.50x |
| 16 | 16.00x | 12.01x |

The measured speedup was lower than predicted because of potential multiprocessing overhead, including process creation, communication, and scheduling. The theoretical maximum is not realistic because the program has only 64 independent chunks and the model excludes parallel overhead.

## Conclusion

Parallel computing significantly reduced execution time, achieving a 12.01x speedup with 16 cores. The results suggest that the program is CPU-bound, although practical overhead prevents ideal scaling.

Using more trials and different problem sizes could improve the reliability of the analysis.

## AI Assistance

ChatGPT was used to assist with code implementation, and documentation. 