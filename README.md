
# COMPFOR 203 - Project 2

## Overview

This project extends Project 1 by implementing parallel
computing for the sum of squares calculation.

The goal is to investigate how increasing the number of
CPU cores affects execution time, speedup, and parallel
efficiency on the Great Lakes HPC cluster.

## Implementation

The program divides the calculation into fixed chunks.
The serial implementation processes the chunks sequentially,
while the parallel implementation distributes them across
multiple processes using Python's multiprocessing module.

Both implementations perform the same calculation.

## Environment Setup

```bash
module load mamba/py3.12
mamba env create -f environment.yml
mamba activate compfor203-project2
```

## Running Tests

```bash
python -m pytest -v
```

## Running on Great Lakes

```bash
mkdir -p logs results

for cores in 1 2 4 8 16
do
    sbatch --cpus-per-task="$cores" run_job.sh
done
```

## Experimental Methodology

- Problem size: 100,000,000
- Number of chunks: 64
- CPU counts: 1, 2, 4, 8, and 16
- Trials per configuration: 3
- Timing method: time.perf_counter()

The problem size and number of chunks remain constant
across all configurations.

## Performance Results

To be completed after the experiments.

## CPU-bound vs. Memory-bound

To be completed using timing and SLURM accounting data.

## Amdahl's Law

To be completed using the measured serial execution times.

## Conclusion

To be completed after the performance analysis.

## AI Assistance

ChatGPT was used to assist with project planning and
drafting the implementation.
