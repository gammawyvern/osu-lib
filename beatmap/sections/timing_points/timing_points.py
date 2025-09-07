from dataclasses import dataclass
from typing import List

from ..section import Section
from .timing_point import TimingPoint

@dataclass
class TimingPoints(Section):
    timing_points: List[TimingPoint]

    @staticmethod
    def from_lines(lines: List[str]) -> "TimingPoints":
        return TimingPoints(
            timing_points=[TimingPoint.from_line(line) for line in lines]
        )

    def __str__(self):
        timing_point_strings: List[str] = [
                str(timing_point) for timing_point in self.timing_points
        ]

        return '\n'.join([f"[{self.__class__.__name__}]"] + timing_point_strings)
