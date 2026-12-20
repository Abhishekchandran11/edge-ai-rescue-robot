from rescue_robot.navigation import decide

def test_disarmed_never_moves():
    result = decide(2.0, motors_enabled=False)
    assert (result.left, result.right) == (0.0, 0.0)
    assert result.state == "DISARMED"

def test_missing_range_stops():
    result = decide(None, motors_enabled=True)
    assert (result.left, result.right) == (0.0, 0.0)
    assert result.state == "STOP"

def test_close_obstacle_stops():
    result = decide(0.25, threshold_m=0.60, motors_enabled=True)
    assert (result.left, result.right) == (0.0, 0.0)

def test_clear_range_uses_low_speed():
    result = decide(1.5, threshold_m=0.60, motors_enabled=True)
    assert result.left == result.right == 0.10
