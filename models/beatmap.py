from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Type

from .general import General
from .metadata import Metadata
from .difficulty import Difficulty 
from .timing_point import TimingPoint
from .hit_object import HitObject 
from .colour import ColourOption

@dataclass
class Beatmap:
    file_format: str
    general: General
    metadata: Metadata
    difficulty: Difficulty
    timing_points: List[TimingPoint]
    colours: List[ColourOption]
    hit_objects: List[HitObject]

    @staticmethod
    def get_section_lines(file_string: str, section_string: str) -> List[str]:
        file_lines: List[str] = [line.strip() for line in file_string.splitlines()]
        section_lines = file_lines[file_lines.index(f"[{section_string}]") + 1:]
        try:
            section_lines = section_lines[:section_lines.index("")]
        except:
            pass

        return section_lines

    @staticmethod
    def from_string(string: str) -> Beatmap:
        return Beatmap(
            file_format=string.splitlines()[0],
            general=General.from_lines(Beatmap.get_section_lines(string, "General")),
            metadata=Metadata.from_lines(Beatmap.get_section_lines(string, "Metadata")),
            difficulty=Difficulty.from_lines(Beatmap.get_section_lines(string, "Difficulty")),
            timing_points=[TimingPoint.from_line(line) for line in Beatmap.get_section_lines(string, "TimingPoints")],
            colours=[ColourOption.from_line(line) for line in Beatmap.get_section_lines(string, "Colours")],
            hit_objects=[HitObject.from_line(line) for line in Beatmap.get_section_lines(string, "HitObjects")]
        )

    def __str__(self):
        section_strings: List[str] = [
            self.file_format,
            str(self.general),
            str(self.metadata),
            str(self.difficulty),
            '\n'.join(map(str, ["[TimingPoints]"] + self.timing_points)),
            '\n'.join(map(str, ["[Colours]"] + self.colours)),
            '\n'.join(map(str, ["[HitObjects]"] + self.hit_objects))
        ]

        return '\n\n'.join(section_strings)

