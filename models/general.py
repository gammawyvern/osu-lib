from dataclasses import dataclass
from decimal import Decimal

from .section import Section

@dataclass
class General(Section):
    audio_filename: str
    audio_lead_in: int = None
    preview_time: int = None
    countdown: int = None
    sample_set: str = None
    stack_leniency: Decimal = None
    mode: int = None
    letterbox_in_breaks: bool = None
    use_skin_sprites: bool = None
    overlay_position: str = None
    skin_preference: str = None
    epilepsy_warning: bool = None
    countdown_offset: int = None
    special_style: bool = None
    widescreen_storyboard: bool = None
    sample_match_playback_rate: bool = None

