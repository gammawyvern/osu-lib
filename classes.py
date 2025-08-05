from dataclasses import dataclass
from typying import List

@dataclass
class TimingPoint:
    time: int
    beat_length: float
    meter: int
    uninherited: bool

