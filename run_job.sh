#!/bin/bash
#SBATCH --job-name=compfor203-p2
#SBATCH --account=compfor203f26s001_class
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:10:00
#SBATCH --output=logs/job-%j.out
#SBATCH --error=logs/job-%j.err

set -e

cd "$SLURM_SUBMIT_DIR"

module load mamba/py3.12

export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1

eval "$(mamba shell hook --shell bash)"

mamba activate compfor203-project2

python main.py \
    --cores "$SLURM_CPUS_PER_TASK" \
    --n 100000000 \
    --chunks 64 \
    --trials 3
