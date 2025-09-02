from typing import Dict, List

from models import Beatmap

def main():
    with open("./assets/reanimate.osu", 'r') as file:
        file_content: str = file.read() 

    Beatmap.from_string(file_content)

if __name__ == "__main__":
    main()

