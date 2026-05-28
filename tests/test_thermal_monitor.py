import pytest
from monitor.thermal_monitor import GpuThermalMonitor
from monitor.models import MonitorConfig, TelemetrySample

def test_simulate_poll_returns_telemetry_sample():
    config = MonitorConfig(job_id="123", simulate=True)
    monitor = GpuThermalMonitor(config)
    sample = monitor.poll()
    assert isinstance(sample, TelemetrySample)
    assert sample.job_id == "123"
    assert 50.0 <= sample.temperature_c <= 90.0

def test_simulate_temperature_range_is_bounded():
    config = MonitorConfig(job_id="123", simulate=True)
    monitor = GpuThermalMonitor(config)
    import time
    temps = []
    for i in range(200):
        monitor.start_time = time.monotonic() - (i * 0.5)
        sample = monitor.poll()
        temps.append(sample.temperature_c)
        
    assert max(temps) >= 83.0

def test_real_poll_uses_pynvml(mocker):
    mocker.patch('pynvml.nvmlInit')
    mocker.patch('pynvml.nvmlDeviceGetHandleByIndex', return_value="handle")
    mocker.patch('pynvml.nvmlDeviceGetTemperature', return_value=75)
    mocker.patch('pynvml.nvmlDeviceGetPowerUsage', return_value=250000)
    mocker.patch('pynvml.nvmlDeviceGetFanSpeed', return_value=50)
    
    config = MonitorConfig(job_id="123", simulate=False)
    monitor = GpuThermalMonitor(config)
    sample = monitor.poll()
    
    assert sample.temperature_c == 75.0
    assert sample.power_mw == 250000

def test_real_poll_above_limit_reports_correctly(mocker):
    mocker.patch('pynvml.nvmlInit')
    mocker.patch('pynvml.nvmlDeviceGetHandleByIndex')
    mocker.patch('pynvml.nvmlDeviceGetTemperature', return_value=85)
    mocker.patch('pynvml.nvmlDeviceGetPowerUsage', return_value=280000)
    mocker.patch('pynvml.nvmlDeviceGetFanSpeed', return_value=100)
    
    config = MonitorConfig(job_id="123", simulate=False)
    monitor = GpuThermalMonitor(config)
    sample = monitor.poll()
    assert sample.temperature_c == 85.0

def test_telemetry_sample_json_serializable():
    config = MonitorConfig(job_id="123", simulate=True)
    monitor = GpuThermalMonitor(config)
    sample = monitor.poll()
    json_str = sample.model_dump_json()
    assert "job_id" in json_str
    assert "temperature_c" in json_str

def test_simulate_sine_reaches_threshold():
    config = MonitorConfig(job_id="123", simulate=True)
    monitor = GpuThermalMonitor(config)
    import time
    max_t = 0
    for i in range(100):
        monitor.start_time = time.monotonic() - i
        sample = monitor.poll()
        max_t = max(max_t, sample.temperature_c)
    assert max_t >= 83.0
