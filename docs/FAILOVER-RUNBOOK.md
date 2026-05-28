# Thermal Failover Runbook

This runbook describes the automated hysteresis logic of the `gpu-monitor`.

## Thresholds
- **Limit Temperature**: 83.0°C (NVIDIA safe ceiling - 2°C)
- **Resume Temperature**: 78.0°C

## Automated Failover (Hysteresis)
1. **SUSPEND**: When temperature crosses 83°C, the daemon issues `scontrol suspend <jobid>`. The GPU load drops instantly.
2. **COOLING**: While suspended, the temperature gradually falls. The daemon takes no action, preventing oscillation.
3. **RESUME**: Once temperature drops below 78°C, the daemon issues `scontrol resume <jobid>`.

## Simulation Mode
Run with `--simulate` to generate a synthetic sine-wave temperature profile:
`T(t) = 70 + 20 * sin(2πt/60)`
This allows testing the suspend/resume loop without physical hardware.
