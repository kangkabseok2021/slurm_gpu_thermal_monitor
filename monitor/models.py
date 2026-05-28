from enum import Enum
from pydantic import BaseModel, Field

class FailoverAction(str, Enum):
    NONE = "NONE"
    SUSPEND = "SUSPEND"
    RESUME = "RESUME"

class TelemetrySample(BaseModel):
    ts_iso: str
    gpu_index: int
    temperature_c: float
    power_mw: int
    fan_speed_pct: int = Field(ge=0, le=100)
    job_id: str
    action: FailoverAction = FailoverAction.NONE
    suspended: bool = False

class MonitorConfig(BaseModel):
    job_id: str
    gpu_index: int = 0
    temp_limit_c: float = 83.0
    temp_resume_c: float = 78.0
    poll_interval_s: float = 2.0
    simulate: bool = False
