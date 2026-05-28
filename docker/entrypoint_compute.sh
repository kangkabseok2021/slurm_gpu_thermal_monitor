#!/bin/bash
while [ ! -f /etc/munge/munge.key ]; do
    echo "Waiting for munge.key..."
    sleep 1
done
chown -R munge:munge /etc/munge
chmod 400 /etc/munge/munge.key
gosu munge munged
exec slurmd -D -N $SLURMD_NODENAME
