from dataclasses import dataclass
from typing import List

from ..section import Section
from .colour import ColourOption

@dataclass
class Colours(Section):
    colours: List[ColourOption]

    @staticmethod
    def from_lines(lines: List[str]) -> "Colours":
        return Colours(
            colours=[ColourOption.from_line(line) for line in lines]
        )

    def __str__(self):
        colour_strings: List[str] = [
                str(colour) for colour in self.colours
        ]

        return '\n'.join([f"[{self.__class__.__name__}]"] + colour_strings)
