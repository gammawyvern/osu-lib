from __future__ import annotations
from dataclasses import dataclass
from typing import List

@dataclass
class TimingPoint:
    time: int
    beat_length: float
    meter: int
    sample_set: int
    sample_index: int
    volume: int
    uninherited: bool
    effects: int

    @staticmethod
    def from_line(line: str) -> TimingPoint:
        values: List[str] = line.split(',')
        if len(values) != 8:
            raise Exception(f"Timing point line was incorrect: {values}")

        return TimingPoint(
            time=int(values[0]),
            beat_length=float(values[1]),
            meter=int(values[2]),
            sample_set=int(values[3]),
            sample_index=int(values[4]),
            volume=int(values[5]),
            uninherited=(values[6] != "0"),
            effects=int(values[7])
        )

