from dataclasses import dataclass, fields
from typing import Dict, List, Type

from .sections import Section, General, Metadata, Difficulty, TimingPoints, Colours, HitObjects

@dataclass
class Beatmap:
    file_format: str
    general: General
    metadata: Metadata
    difficulty: Difficulty
    timing_points: TimingPoints
    colours: Colours
    hit_objects: HitObjects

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
    def from_string(string: str) -> "Beatmap":
        return Beatmap(
            file_format=string.splitlines()[0],
            general=General.from_lines(Beatmap.get_section_lines(string, "General")),
            metadata=Metadata.from_lines(Beatmap.get_section_lines(string, "Metadata")),
            difficulty=Difficulty.from_lines(Beatmap.get_section_lines(string, "Difficulty")),
            timing_points=TimingPoints.from_lines(Beatmap.get_section_lines(string, "TimingPoints")),
            colours=Colours.from_lines(Beatmap.get_section_lines(string, "Colours")),
            hit_objects=HitObjects.from_lines(Beatmap.get_section_lines(string, "HitObjects"))
        )

    def __str__(self):
        sections: List[Section | str] = [getattr(self, field.name) for field in fields(self)]
        return '\n\n'.join(map(str, sections))

