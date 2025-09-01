from __future__ import annotations
from dataclasses import dataclass

from .hit_object import HitObject, HitSample

@dataclass
class Slider(HitObject):
    def from_line(line: str) -> Slider:
        pass

