from dataclasses import dataclass
from typing import Optional

@dataclass
class NavigationDecision:
    left: float
    right: float
    state: str
    reason: str

def decide(front_distance_m: Optional[float], threshold_m: float = 0.60,
           motors_enabled: bool = False) -> NavigationDecision:
    """Conservative baseline: stop if range is missing or obstacle is too close.

    This is not full autonomous navigation or a safety-certified controller.
    """
    if not motors_enabled:
        return NavigationDecision(0.0, 0.0, "DISARMED", "Motor output disabled")
    if front_distance_m is None:
        return NavigationDecision(0.0, 0.0, "STOP", "No valid front range reading")
    if front_distance_m <= threshold_m:
        return NavigationDecision(0.0, 0.0, "STOP", "Obstacle inside safety threshold")
    return NavigationDecision(0.10, 0.10, "CAUTIOUS_FORWARD",
                              "Clear front range; low-speed test command only")
