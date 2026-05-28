import time
import math
from datetime import datetime, timezone
import pynvml
from .models import MonitorConfig, TelemetrySample

class GpuThermalMonitor:
    def __init__(self, config: MonitorConfig):
        self.config = config
        self.start_time = time.monotonic()
        if not self.config.simulate:
            pynvml.nvmlInit()
            self.handle = pynvml.nvmlDeviceGetHandleByIndex(self.config.gpu_index)

    def shutdown(self):
        if not self.config.simulate:
            try:
                pynvml.nvmlShutdown()
            except pynvml.NVMLError:
                pass

    def poll(self) -> TelemetrySample:
        ts_iso = datetime.now(timezone.utc).isoformat()
        
        if self.config.simulate:
            t = time.monotonic() - self.start_time
            # T(t) = 70 + 20*sin(2pi*t/60)
            temp = 70.0 + 20.0 * math.sin(2 * math.pi * t / 60.0)
            power = int(250000 + 30000 * math.sin(2 * math.pi * t / 60.0))
            fan = min(100, max(0, int(50 + 40 * (temp - 70) / 20)))
        else:
            temp = float(pynvml.nvmlDeviceGetTemperature(self.handle, pynvml.NVML_TEMPERATURE_GPU))
            power = pynvml.nvmlDeviceGetPowerUsage(self.handle)
            fan = pynvml.nvmlDeviceGetFanSpeed(self.handle)

        return TelemetrySample(
            ts_iso=ts_iso,
            gpu_index=self.config.gpu_index,
            temperature_c=temp,
            power_mw=power,
            fan_speed_pct=fan,
            job_id=self.config.job_id
        )
