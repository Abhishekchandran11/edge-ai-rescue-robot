from dataclasses import dataclass

@dataclass
class MotorCommand:
    left: float = 0.0
    right: float = 0.0

class MotorController:
    """Simulation-first motor interface. Real hardware is intentionally not guessed."""
    def __init__(self, enabled: bool = False, backend: str = "simulation"):
        self.enabled = enabled
        self.backend = backend
        self.last_command = MotorCommand()
        if backend != "simulation" and enabled:
            raise NotImplementedError(
                "Implement a driver for your exact motor controller before enabling motors."
            )

    def drive(self, left: float, right: float) -> MotorCommand:
        left = max(-1.0, min(1.0, float(left)))
        right = max(-1.0, min(1.0, float(right)))
        if not self.enabled:
            left = right = 0.0
        self.last_command = MotorCommand(left, right)
        return self.last_command

    def stop(self) -> MotorCommand:
        return self.drive(0.0, 0.0)
