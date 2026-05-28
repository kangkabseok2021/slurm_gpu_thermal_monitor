#!/bin/bash
echo "=== Node Status ==="
sinfo
echo ""
echo "=== Running Jobs ==="
squeue
echo ""
echo "=== Node Details ==="
scontrol show nodes
