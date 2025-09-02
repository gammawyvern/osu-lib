from typing import Dict, List

from models import TimingPoint, HitObject
from utils import file_parser

def main():
    with open("./assets/reanimate.osu", 'r') as file:
        file_content: str = file.read() 

    sections: Dict[str, list] = file_parser.get_sections(file_content)

    # Timing Point Setup
    timing_point_lines: List[str] = sections.get("TimingPoints")
    timing_points: List[TimingPoint] = [TimingPoint.from_line(line) for line in timing_point_lines] 

    for point in timing_points:
        print(point)

    # Hit Object Setup
    hit_object_lines: List[str] = sections.get("HitObjects")
    hit_objects: List[HitObject] = [HitObject.from_line(line) for line in hit_object_lines]

if __name__ == "__main__":
    main()

