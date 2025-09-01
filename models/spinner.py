from __future__ import annotations
from dataclasses import dataclass

from .hit_object import HitObject, HitSample

@dataclass
class Spinner(HitObject):
    def from_line(line: str) -> Spinner:
        pass

