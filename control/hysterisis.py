from enum import Enum, auto


class HysteresisMode(Enum):
    INCREASING = auto()
    DECREASING = auto()


class Hysteresis:
    def __init__(
        self,
        lower_threshold: float,
        upper_threshold: float,
        initial_state: bool = False,
        mode: HysteresisMode = HysteresisMode.INCREASING,
    ):
        """
        Stateful hysteresis with type-safe direction mode.

        Args:
            lower_threshold (float): Lower switching threshold
            upper_threshold (float): Upper switching threshold
            initial_state (bool): Initial output state
            mode (HysteresisMode): Direction of hysteresis evaluation
        """
        if lower_threshold >= upper_threshold:
            raise ValueError("lower_threshold must be less than upper_threshold")

        if not isinstance(mode, HysteresisMode):
            raise TypeError("mode must be an instance of HysteresisMode")

        self.lower = lower_threshold
        self.upper = upper_threshold
        self.state = initial_state
        self.mode = mode

    def update(self, value: float) -> bool:
        """
        Update hysteresis state based on input value.

        Args:
            value (float): Input value to evaluate

        Returns:
            bool: Current state after evaluation
        """
        if self.mode is HysteresisMode.INCREASING:
            if value >= self.upper:
                self.state = True
            elif value <= self.lower:
                self.state = False

        elif self.mode is HysteresisMode.DECREASING:
            if value <= self.lower:
                self.state = True
            elif value >= self.upper:
                self.state = False

        return self.state
