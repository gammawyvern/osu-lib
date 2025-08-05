from typing import Dict

from classes import TimingPoint
import parser as parser

with open("./reanimate.osu", 'r') as file:
    file_content: str = file.read() 

sections: Dict[str, list] = parser.get_sections(file_content)
timing_points = sections.get("TimingPoints")
hit_objects = sections.get("HitObjects")
