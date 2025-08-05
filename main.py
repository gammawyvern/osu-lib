import parser as parser

with open("./reanimate.osu", 'r') as file:
    file_content: str = file.read() 

parser.get_sections(file_content)
