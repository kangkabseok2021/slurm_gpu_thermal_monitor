#!/bin/bash
chown munge:munge /etc/munge
mkdir -p /run/munge
chown munge:munge /run/munge
if [ ! -f /etc/munge/munge.key ]; then
    dd if=/dev/urandom bs=1 count=1024 > /etc/munge/munge.key
    chown munge:munge /etc/munge/munge.key
    chmod 400 /etc/munge/munge.key
fi
gosu munge munged
exec slurmctld -D
