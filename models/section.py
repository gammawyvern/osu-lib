from dataclasses import dataclass, fields
from typing import List

from .common import format_value, get_option_name, get_option_value

@dataclass
class Section:
    @classmethod
    def from_lines(cls, lines: List[str]):
        args: Dict[str, any] = {
            field.name: get_option_value(get_option_name(field.name), field.type, lines)
            for field in fields(cls)
        }

        return cls(**args)

    def __str__(self):
        option_lines: List[str] = [
            f"{get_option_name(field.name)}: {format_value(getattr(self, field.name))}"
            for field in fields(self)
            if getattr(self, field.name) is not None
        ]

        return '\n'.join([f"[{self.__class__.__name__}]"] + option_lines)

