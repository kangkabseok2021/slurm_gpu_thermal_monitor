#!/bin/bash
#SBATCH --job-name=matmul
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --output=/jobs/matmul-%j.out

echo "Running on node: $(hostname)"
if [ -f /cuda/build/matmul_gpu ]; then
    echo "Executing GPU matmul"
    /cuda/build/matmul_gpu --size 4096
else
    echo "GPU binary not found, falling back to CPU matmul"
    /cuda/build/matmul_cpu --size 1024
fi
