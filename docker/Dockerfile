FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    slurmd \
    slurmctld \
    munge \
    libmunge-dev \
    gosu \
    python3-pip \
    build-essential \
    cmake \
    iproute2 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Add a non-root slurm user if it doesn't exist, though usually the package creates one
# Just ensure the directories have correct ownership
RUN mkdir -p /var/spool/slurmd /var/spool/slurmctld /var/log/slurm /etc/slurm \
    && chown -R slurm:slurm /var/spool/slurmd /var/spool/slurmctld /var/log/slurm

COPY slurm.conf /etc/slurm/slurm.conf
COPY gres.conf /etc/slurm/gres.conf
COPY cgroup.conf /etc/slurm/cgroup.conf

RUN chown slurm:slurm /etc/slurm/*.conf

COPY entrypoint_controller.sh /entrypoint_controller.sh
COPY entrypoint_compute.sh /entrypoint_compute.sh

RUN chmod +x /entrypoint_controller.sh /entrypoint_compute.sh
