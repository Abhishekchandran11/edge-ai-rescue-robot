from dataclasses import dataclass
from typing import Optional

@dataclass
class LidarReading:
    front_distance_m: Optional[float] = None

class Lidar:
    """Protocol-neutral placeholder.

    Different LiDARs use different packet formats. Do not parse arbitrary serial
    bytes as distances. Implement this class using the manual/SDK for your model.
    """
    def __init__(self, enabled: bool = False, port: str = "", baudrate: int = 115200):
        self.enabled = enabled
        self.port = port
        self.baudrate = baudrate

    def read(self) -> LidarReading:
        if self.enabled:
            raise NotImplementedError(
                "Add the packet parser/SDK for your exact LiDAR model."
            )
        return LidarReading()
