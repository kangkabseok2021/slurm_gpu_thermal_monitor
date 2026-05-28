# CUDA Tiled Matrix Multiplication Performance

This document describes the performance characteristics of the `matmul.cu` implementation.

## Tiled Approach vs Naive Approach
- **Naive approach**: Each thread computes one output element by reading `2N` values from global memory.
- **Tiled approach**: Threads cooperatively load `TILE_SIZE x TILE_SIZE` blocks into shared memory. Global memory reads are reduced by a factor of `TILE_SIZE` (e.g., 16x reduction with `TILE_SIZE=16`).

## Shared Memory & Occupancy
- Shared memory required per block: `2 * 16 * 16 * 4 bytes = 2 KB`.
- This easily fits into the L1/Shared Memory of modern NVIDIA architectures, allowing high theoretical occupancy (up to 82 blocks per SM on A100).

## GFLOPS Calculation
The total floating-point operations for an N x N matrix multiplication is `2N^3`.
GFLOPS is calculated via `cudaEventElapsedTime` as:
`GFLOPS = (2 * N^3) / (time_ms * 1e6)`
