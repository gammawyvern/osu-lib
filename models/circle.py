from __future__ import annotations
from dataclasses import dataclass

from .hit_object import HitObject, HitSample

@dataclass
class Circle(HitObject):
    def from_line(line: str) -> Circle:
        pass

