import time
import argparse
import sys
from .models import MonitorConfig
from .thermal_monitor import GpuThermalMonitor
from .failover import SlurmFailoverController

def main():
    parser = argparse.ArgumentParser(description="GPU Thermal Monitor for Slurm")
    parser.add_argument("--job-id", type=str, required=True, help="Slurm Job ID to monitor")
    parser.add_argument("--simulate", action="store_true", help="Run in simulation mode (no NVML)")
    parser.add_argument("--poll-interval", type=float, default=2.0, help="Polling interval in seconds")
    args = parser.parse_args()

    config = MonitorConfig(
        job_id=args.job_id,
        simulate=args.simulate,
        poll_interval_s=args.poll_interval
    )

    monitor = GpuThermalMonitor(config)
    controller = SlurmFailoverController(config)

    try:
        while True:
            sample = monitor.poll()
            sample = controller.evaluate(sample)
            print(sample.model_dump_json(), flush=True)
            time.sleep(config.poll_interval_s)
    except KeyboardInterrupt:
        pass
    finally:
        monitor.shutdown()

if __name__ == "__main__":
    main()
