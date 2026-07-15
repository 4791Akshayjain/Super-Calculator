from enum import Enum, auto


class Operation(Enum):
    ARITHMETIC = auto()
    EXPRESSION = auto()
    POWER = auto()
    POWER_TOWER = auto()
    FACTORIAL = auto()
    CONSTANT = auto()
    ROOT = auto()
    PRIME = auto()


class CalculationStatus(Enum):
    SUCCESS = auto()
    ERROR = auto()
    CANCELLED = auto()