from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Colour:
    r: int
    g: int
    b: int

    @staticmethod
    def from_line(line: str):
        values: List[str] = line.split(',')
        if len(values) != 3:
            raise Exception(f"Color line invalid: {line}")

        return Colour(
            r=int(values[0]),
            g=int(values[1]),
            b=int(values[2])
        ) 

    def __str__(self):
        return f"{self.r},{self.g},{self.b}"

@dataclass
class ColourOption:
    option: str
    colour: Colour

    @staticmethod
    def from_line(line: str):
        values: List[str] = line.split(':')
        if len(values) != 2:
            raise Exception(f"ColorOption line invalid: {line}")

        return ColourOption(
            option=values[0].strip(),
            colour=Colour.from_line(values[1].strip())
        )

    def __str__(self):
        return f"{self.option} : {self.colour}"

