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
        if not line:
            line = "0:0:0:0:"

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

_CIRCLE_FLAG_BIT = 1 << 0
_SLIDER_FLAG_BIT = 1 << 1
_SPINNER_FLAG_BIT = 1 << 3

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

        hit_object: HitObject = HitObject(
            x=
        )

        hit_object_type: int = int(line.split(',')[3])

        if hit_object_type & _CIRCLE_FLAG_BIT:
            return Circle.from_line(line)

        if hit_object_type & _SLIDER_FLAG_BIT:
            return Slider.from_line(line)

        if hit_object_type & _SPINNER_FLAG_BIT:
            return Spinner.from_line(line)
        
        raise Exception(f"Hit Object line type invalid: {type}")

@dataclass
class Circle(HitObject):
    def from_line(line: str) -> Circle:
        pass

@dataclass
class Slider(HitObject):
    def from_line(line: str) -> Slider:
        pass

@dataclass
class Spinner(HitObject):
    def from_line(line: str) -> Spinner:
        pass

