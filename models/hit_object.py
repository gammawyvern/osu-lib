from __future__ import annotations
from dataclasses import dataclass
from typing import List

@dataclass
class HitSample:
    normal_set: int
    additional_set: int
    index: int
    volume: int
    filename: str

    @staticmethod
    def from_line(line: str) -> HitSample:
        values: List[str] = line.split(':')
        if len(values) != 5:
            raise Exception(f"Hit Sample string was incorrect: {values}")

        return HitSample(
            normal_set=int(values[0]),
            additional_set=int(values[1]),
            index=int(values[2]),
            volume=int(values[3]),
            filename=values[4]
        )

@dataclass
class HitObject:
    x: int
    y: int
    time: int
    type: int
    hit_sound: int
    # Object Params skipped here
    hit_sample: HitSample

    @staticmethod
    def from_line(line: str) -> HitObject:
        # Defer creation to correct class based on type
        raise Exception(f"Not implemented.")

