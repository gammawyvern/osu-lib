from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Type

from .timing_point import TimingPoint
from .hit_object import HitObject 
from .colour import ColourOption


_SECTION_MAP: Dict[str, Type] = {
    # "General": ,
    # "Editor": ,
    # "Metadata": ,
    # "Difficulty": ,
    # "Events": ,
    "TimingPoints": TimingPoint,
    "Colours": ColourOption,
    "HitObjects": HitObject,
}


@dataclass
class Beatmap:
    file_format: str
    timing_points: List[TimingPoint]
    colours: List[ColourOption]
    hit_objects: List[HitObject]

    @staticmethod
    def get_section(file_string: str, section_string: str) -> List[str]:
        file_lines: List[str] = [line.strip() for line in file_string.split('\n')]
        section_lines = file_lines[file_lines.index(f"[{section_string}]") + 1:]
        try:
            section_lines = section_lines[:section_lines.index("")]
        except:
            pass

        return section_lines

    @staticmethod
    def from_string(string: str) -> Beatmap:
        return Beatmap(
            file_format=string.split('\n')[0],
            timing_points=[TimingPoint.from_line(line) for line in Beatmap.get_section(string, "TimingPoints")],
            colours=[ColourOption.from_line(line) for line in Beatmap.get_section(string, "Colours")],
            hit_objects=[HitObject.from_line(line) for line in Beatmap.get_section(string, "HitObjects")]
        )

    def __str__(self):
        section_strings: List[str] = [
            self.file_format,
            '\n'.join(map(str, ["[TimingPoints]"] + self.hit_objects)),
            '\n'.join(map(str, ["[Colours]"] + self.colours)),
            '\n'.join(map(str, ["[HitObjects]"] + self.hit_objects))
        ]

        return '\n\n'.join(section_strings)

