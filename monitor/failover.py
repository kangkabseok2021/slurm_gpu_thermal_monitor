import subprocess
from .models import MonitorConfig, TelemetrySample, FailoverAction

class SlurmFailoverController:
    def __init__(self, config: MonitorConfig):
        self.config = config
        self._suspended = False

    def evaluate(self, sample: TelemetrySample) -> TelemetrySample:
        action = FailoverAction.NONE

        if sample.temperature_c >= self.config.temp_limit_c and not self._suspended:
            res = subprocess.run(["scontrol", "suspend", self.config.job_id], capture_output=True, text=True)
            if res.returncode != 0:
                raise RuntimeError(f"Failed to suspend job: {res.stderr}")
            self._suspended = True
            action = FailoverAction.SUSPEND
            
        elif sample.temperature_c < self.config.temp_resume_c and self._suspended:
            res = subprocess.run(["scontrol", "resume", self.config.job_id], capture_output=True, text=True)
            if res.returncode != 0:
                raise RuntimeError(f"Failed to resume job: {res.stderr}")
            self._suspended = False
            action = FailoverAction.RESUME

        return sample.model_copy(update={"action": action, "suspended": self._suspended})
