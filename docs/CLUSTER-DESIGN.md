# Slurm Cluster Design

This project spins up a multi-node Slurm cluster entirely within Docker, simulating a typical HPC environment.

## Components
- **slurmctld**: The control node. Runs `munged` and `slurmctld`. Mounts `slurm.conf`.
- **slurmd[1-2]**: The compute nodes. Runs `munged` and `slurmd`.

## Features
- **Munge Authentication**: A shared Docker volume (`munge-key`) distributes the key securely to all nodes before starting daemons.
- **Simulated GPUs**: `gres.conf` uses `AutoDetect=off` and `File=/dev/null` to simulate `gpu:1` on each compute node without requiring physical hardware passthrough.
- **Volume Mounts**: The `jobs/` and `cuda/` directories are bind-mounted to all nodes to simulate a shared NFS filesystem.
