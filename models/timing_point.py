from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal
from typing import List

def format_attribute(attribute: any):
    if isinstance(attribute, bool):
        return "1" if attribute else "0" 

    return str(attribute)

@dataclass
class TimingPoint:
    time: int
    beat_length: Decimal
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
            beat_length=Decimal(values[1]),
            meter=int(values[2]),
            sample_set=int(values[3]),
            sample_index=int(values[4]),
            volume=int(values[5]),
            uninherited=(values[6] != "0"),
            effects=int(values[7])
        )

        def __str__(self):
            attributes: List[any] = [
                self.time, self.beat_length, self.meter,
                self.sample_set, self.sample_index,
                self.volume, self.uninherited, self.effects
            ] 

            return ','.join(map(format_attribute, attributes))

