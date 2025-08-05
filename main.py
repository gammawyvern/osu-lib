from typing import Dict

import parser as parser

with open("./reanimate.osu", 'r') as file:
    file_content: str = file.read() 

sections: Dict[str, list] = parser.get_sections(file_content)

