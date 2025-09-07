from typing import Dict, List

from models import Beatmap

def main():
    with open("./assets/reanimate.osu", 'r') as file:
        file_content: str = file.read() 

    beatmap = Beatmap.from_string(file_content)

    print(beatmap)

if __name__ == "__main__":
    main()

