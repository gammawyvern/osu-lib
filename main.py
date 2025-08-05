from typing import Dict, List

from classes import TimingPoint
import parser as parser

def main():
    with open("./reanimate.osu", 'r') as file:
        file_content: str = file.read() 

    sections: Dict[str, list] = parser.get_sections(file_content)

    # Timing Point Setup

    timing_point_lines: List[str] = sections.get("TimingPoints")
    timing_points: List[TimingPoint] = [TimingPoint.from_line(line) for line in timing_point_lines] 
    for timing_point in timing_points:
        print(timing_point)

    # Hit Object Setup

    hit_object_lines: List[str] = sections.get("HitObjects")

if __name__ == "__main__":
    main()

