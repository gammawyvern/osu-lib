from typing import List, Optional, get_type_hints
import re

def parse_value(value_string: str, value_type: type):
    if value_type == bool:
        return value_string != '0'

    return value_type(value_string)

def format_value(attribute: any):
    if isinstance(attribute, bool):
        return "1" if attribute else "0" 

    return str(attribute)

def get_option_name(attribute_name: str):
    return ''.join(word.capitalize() for word in attribute_name.split('_'))

def get_option_value(option_name: str, option_type: str, option_lines: List[str]) -> Optional[any]:
    option_pattern: str = re.compile(rf"^(?i:{re.escape(option_name)})\s*:(.*)$")
    option_matches: list = [m for line in option_lines if (m := option_pattern.match(line))]

    match len(option_matches):
        case 0:
            return None
        case 1:
            return parse_value(option_matches[0].group(1).strip(), option_type)
        case _:
            raise Exception(f"Option had invalid matches: {option_matches}")

