# Containerized Slurm Cluster & GPU Thermal Monitor

![CI Status](https://github.com/kangkabseok2021/slurm_gpu_thermal_monitor/actions/workflows/ci.yml/badge.svg)

A complete simulated HPC environment with automated GPU thermal failover.

| Project | Description | Docs |
|---|---|---|
| **Slurm Cluster** | Docker-compose based 3-node Slurm cluster with simulated GPUs | [docs/CLUSTER-DESIGN.md](docs/CLUSTER-DESIGN.md) |
| **CUDA Kernels** | Tiled Matrix Multiplication (C++17/CUDA) with CPU fallback | [docs/CUDA-PERFORMANCE.md](docs/CUDA-PERFORMANCE.md) |
| **Thermal Monitor** | Python/Pydantic failover controller with thermal hysteresis | [docs/FAILOVER-RUNBOOK.md](docs/FAILOVER-RUNBOOK.md) |

## Quick Start

### 1. Build and Start the Cluster
```bash
docker compose build
docker compose up -d
sleep 15  # Wait for daemons to elect controller
docker exec slurmctld sinfo
```

### 2. Compile and Submit Job
```bash
docker exec slurmctld bash -c "cd /cuda && cmake -B build && cmake --build build"
docker exec slurmctld bash -c "cd /jobs && ./submit_matmul.sh"
```

### 3. Monitor and Failover
```bash
# In another terminal, run the monitor in simulation mode
uv run gpu-monitor --job-id 2 --simulate
```
