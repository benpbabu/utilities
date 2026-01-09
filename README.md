# utilities

A Python package containing commonly utilized utility functions for various engineering tasks.

## Installation

To use this package, ensure the parent directory (`python_scripts`) is in your Python path, or install it in development mode:

```bash
pip install -e /path/to/python_scripts/utilities
```

## Index

- [Control Module](#control-module)
  - [Hysteresis](#hysteresis)

## Modules

### Control Module

The `control` module provides utilities for control system implementations.

#### Hysteresis

**Location:** `control/hysterisis.py`

A stateful hysteresis implementation with type-safe direction modes for threshold-based control systems.

**Classes:**
- `HysteresisMode(Enum)`: Enumeration defining hysteresis evaluation direction
  - `INCREASING`: Triggers state on rising values
  - `DECREASING`: Triggers state on falling values

- `Hysteresis`: Main hysteresis controller class
  - `__init__(lower_threshold, upper_threshold, initial_state=False, mode=HysteresisMode.INCREASING)`
    - Creates a hysteresis controller with configurable thresholds and mode
  - `update(value)`: Evaluates input value and returns current state

**Usage Example:**
```python
from utilities.control import Hysteresis, HysteresisMode

# Create hysteresis controller for temperature control
thermostat = Hysteresis(
    lower_threshold=20.0,
    upper_threshold=22.0,
    initial_state=False,
    mode=HysteresisMode.INCREASING
)

# Update with temperature readings
heating_on = thermostat.update(21.5)  # Returns current state
```
