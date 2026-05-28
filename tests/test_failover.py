import pytest
from monitor.failover import SlurmFailoverController
from monitor.models import MonitorConfig, TelemetrySample, FailoverAction

def create_sample(temp: float) -> TelemetrySample:
    return TelemetrySample(
        ts_iso="2026-05-28T00:00:00Z",
        gpu_index=0,
        temperature_c=temp,
        power_mw=100000,
        fan_speed_pct=50,
        job_id="12345"
    )

def test_no_action_below_limit(mocker):
    mock_run = mocker.patch('subprocess.run')
    config = MonitorConfig(job_id="12345")
    controller = SlurmFailoverController(config)
    
    sample = controller.evaluate(create_sample(80.0))
    
    assert sample.action == FailoverAction.NONE
    assert not sample.suspended
    mock_run.assert_not_called()

def test_suspend_triggered_at_limit(mocker):
    class MockResult:
        returncode = 0
    mock_run = mocker.patch('subprocess.run', return_value=MockResult())
    config = MonitorConfig(job_id="12345")
    controller = SlurmFailoverController(config)
    
    sample = controller.evaluate(create_sample(83.0))
    
    assert sample.action == FailoverAction.SUSPEND
    assert sample.suspended
    mock_run.assert_called_once_with(["scontrol", "suspend", "12345"], capture_output=True, text=True)

def test_resume_triggered_below_resume_threshold(mocker):
    class MockResult:
        returncode = 0
    mock_run = mocker.patch('subprocess.run', return_value=MockResult())
    config = MonitorConfig(job_id="12345")
    controller = SlurmFailoverController(config)
    
    # First suspend
    controller.evaluate(create_sample(83.5))
    assert controller._suspended
    
    # Then drop below resume threshold
    sample = controller.evaluate(create_sample(77.0))
    
    assert sample.action == FailoverAction.RESUME
    assert not sample.suspended
    assert mock_run.call_count == 2
    mock_run.assert_called_with(["scontrol", "resume", "12345"], capture_output=True, text=True)

def test_hysteresis_no_premature_resume(mocker):
    class MockResult:
        returncode = 0
    mock_run = mocker.patch('subprocess.run', return_value=MockResult())
    config = MonitorConfig(job_id="12345")
    controller = SlurmFailoverController(config)
    
    # Suspend
    controller.evaluate(create_sample(83.5))
    
    # Drop to 79 (below limit, but above resume threshold)
    sample = controller.evaluate(create_sample(79.0))
    
    assert sample.action == FailoverAction.NONE
    assert sample.suspended
    # Run should only have been called once for suspend
    assert mock_run.call_count == 1
