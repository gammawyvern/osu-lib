from dataclasses import dataclass

from .section import Section

@dataclass
class Metadata(Section):
    title: str
    title_unicode: str
    artist: str
    artist_unicode: str
    creator: str
    version: str
    source: str
    tags: str
    beatmap_i_d: int
    beatmap_set_i_d: int

