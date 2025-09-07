from dataclasses import dataclass
from typing import List

from ..section import Section
from .hit_object import HitObject

@dataclass
class HitObjects(Section):
    hit_objects: List[HitObject]

    @staticmethod
    def from_lines(lines: List[str]) -> "HitObjects":
        return HitObjects(
            hit_objects=[HitObject.from_line(line) for line in lines]
        )

    def __str__(self):
        hit_object_strings: List[str] = [
                str(hit_object) for hit_object in self.hit_objects
        ]

        return '\n'.join([f"[{self.__class__.__name__}]"] + hit_object_strings)
