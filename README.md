# COMPFOR 203 - Project 2

``📍 University of Michigan``

## Overview

This project extends Project 1 by comparing serial and parallel sum of squares calculations using Python's multiprocessing module on Great Lakes.

## How to Run

Create the mamba environment and run tests:

```bash
module load mamba/py3.12
mamba env create -f environment.yml
mamba activate compfor203-project2
python -m pytest
```

Submit SLURM jobs:

```bash
mkdir -p logs results
for cores in 1 2 4 8 16; do
    sbatch --cpus-per-task="$cores" run_job.sh
done
```

Run `python analyze.py` after all jobs finish to generate the results.

## Methodology

- Problem size: 100,000,000
- Chunks: 64
- CPU cores: 1, 2, 4, 8, 16
- Trials: 3 per configuration
- Resources: 1 GB memory, 10-minute time limit

All benchmarks were executed as SLURM batch jobs using the same problem size and chunks. Execution time was measured using `time.perf_counter()`. All 15 trials produced the correct result.

## Results

| Cores | Mean Time (s) | Std. Dev. (s) | Speedup | Efficiency | Predicted Speedup |
|---:|---:|---:|---:|---:|---:|
| 1 | 5.3714 | 0.0026 | 1.00x | 100.00% | 1.00x |
| 2 | 2.8200 | 0.0440 | 1.90x | 95.24% | 2.00x |
| 4 | 1.4670 | 0.1404 | 3.66x | 91.54% | 4.00x |
| 8 | 0.9768 | 0.0689 | 5.50x | 68.74% | 8.00x |
| 16 | 0.4472 | 0.0287 | 12.01x | 75.06% | 16.00x |

![Speedup](results/speedup.png)

Speedup was calculated as serial time divided by parallel time, and efficiency as speedup divided by the number of cores.

## Performance Analysis

### CPU-bound vs. Memory-bound

The program appears to be CPU-bound because it mainly performs integer calculations. The single-core job achieved 94.12% CPU efficiency, while memory usage ranged from 25.67 to 57.92 MiB. Total CPU time remained between 16.30 and 16.72 seconds across configurations.

The three serial trials took 16.11 seconds in total, compared to the SLURM elapsed time of 17 seconds.

### Amdahl's Law

The mean serial execution time was 5.37143325 seconds, including 0.00001765 seconds for setup, 5.37140874 seconds for computation, and 0.00000501 seconds for reduction.

The estimated parallel fraction was 0.99999544, giving a theoretical maximum speedup of 219,225.57x. Actual speedup was lower than predicted, likely due to multiprocessing overhead. The theoretical maximum is unrealistic because the program has only 64 chunks and the model excludes parallel overhead.

## Conclusion

Using 16 cores reduced execution time from 5.37 to 0.45 seconds, achieving a 12.01x speedup. More trials could help explain variations in efficiency.

Benchmark results and SLURM logs are available in `results/` and `logs/`.

## AI Assistance

ChatGPT was used to assist with code implementation, troubleshooting, data analysis, and documentation. For documentation, it helped organize the README, format results tables, explain performance results, and revise the English text.
