#!/bin/bash
cd /jobs
JOBID=$(sbatch matmul_job.sh | awk '{print $4}')
echo "Submitted batch job $JOBID"
while true; do
    STATE=$(sacct -j $JOBID --format=State --noheader | head -n 1 | awk '{print $1}')
    if [[ "$STATE" == "COMPLETED" || "$STATE" == "FAILED" || "$STATE" == "CANCELLED" ]]; then
        echo "Job $JOBID finished with state $STATE"
        break
    fi
    echo "Job $JOBID state: $STATE"
    sleep 5
done
sacct -j $JOBID --format=JobID,State,Elapsed,ExitCode
