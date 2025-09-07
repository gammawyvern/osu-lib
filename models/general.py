from __future__ import annotations
from typing import Optional, Callable, List, Dict, Tuple
from dataclasses import dataclass, fields
from decimal import Decimal
import re

_parse_bool = lambda bool_str: bool_str != '0'

_general_options_type_map: Dict[str, Callable] = {
    "AudioFilename": str,
    "AudioLeadIn": int,
    "PreviewTime": int,
    "Countdown": int,
    "SampleSet": str,
    "StackLeniency": Decimal,
    "Mode": int,
    "LetterboxInBreaks": _parse_bool,
    "UseSkinSprites": _parse_bool,
    "OverlayPostion": str,
    "SkinPreference": str,
    "EpilepsyWarning": _parse_bool,
    "CountdownOffset": int,
    "SpecialStyle": _parse_bool,
    "WidescreenStoryboard": _parse_bool,
    "SampleMatchPlaybackRate": _parse_bool,
}

def format_attribute(attribute: any):
    if isinstance(attribute, bool):
        return "1" if attribute else "0" 

    return str(attribute)

@dataclass
class General:
    audio_filename: str
    audio_lead_in: Optional[int] = None
    preview_time: Optional[int] = None
    countdown: Optional[int] = None
    sample_set: Optional[str] = None
    stack_leniency: Optional[Decimal] = None
    mode: Optional[int] = None
    letterbox_in_breaks: Optional[bool] = None
    use_skin_sprites: Optional[bool] = None
    overlay_position: Optional[str] = None
    skin_preference: Optional[str] = None
    epilepsy_warning: Optional[bool] = None
    countdown_offset: Optional[int] = None
    special_style: Optional[bool] = None
    widescreen_storyboard: Optional[bool] = None
    sample_match_playback_rate: Optional[bool] = None

    @staticmethod
    def _get_option(option_name: str, lines: List[str]) -> Optional[any]:
        if option_name not in _general_options_type_map:
            raise Exception(f"Option name not valid: {option}")

        option_parser: Callable = _general_options_type_map[option_name]
        option_pattern: str = re.compile(rf"^{re.escape(option_name)}\s*:(.*)$")
        option_matches: list = [m for line in lines if (m := option_pattern.match(line))]

        if len(option_matches) > 1:
            raise Exception(f"Option had multiple maches: {option_matches}")

        if len(option_matches) == 1:
            return option_parser(option_matches[0].group(1).strip())

        if len(option_matches) < 1:
            return None

    @staticmethod
    def from_lines(lines: List[str]) -> General:
        audio_filename = General._get_option("AudioFilename", lines)
        if audio_filename == None:
            raise Exception(f"General section lines did not contain required option (AudioFilename): {lines}")

        return General(
            audio_filename=audio_filename,
            audio_lead_in=General._get_option("AudioLeadIn", lines),
            preview_time=General._get_option("PreviewTime", lines),
            countdown=General._get_option("Countdown", lines),
            sample_set=General._get_option("SampleSet", lines),
            stack_leniency=General._get_option("StackLeniency", lines),
            mode=General._get_option("Mode", lines),
            letterbox_in_breaks=General._get_option("LetterboxInBreaks", lines),
            use_skin_sprites=General._get_option("UseSkinSprites", lines),
            overlay_position=General._get_option("OverlayPostion", lines),
            skin_preference=General._get_option("SkinPreference", lines),
            epilepsy_warning=General._get_option("EpilepsyWarning", lines),
            countdown_offset=General._get_option("CountdownOffset", lines),
            special_style=General._get_option("SpecialStyle", lines),
            widescreen_storyboard=General._get_option("WidescreenStoryboard", lines),
            sample_match_playback_rate=General._get_option("SampleMatchPlaybackRate", lines)
        )

    def __str__(self):
        option_tuples: Tuple[str, Optional[any]] = [
            ("AudioFilename", self.audio_filename),
            ("AudioLeadIn", self.audio_lead_in),
            ("PreviewTime", self.preview_time),
            ("Countdown", self.countdown),
            ("SampleSet", self.sample_set),
            ("StackLeniency", self.stack_leniency),
            ("Mode", self.mode),
            ("LetterboxInBreaks", self.letterbox_in_breaks),
            ("UseSkinSprites", self.use_skin_sprites),
            ("OverlayPostion", self.overlay_position),
            ("SkinPreference", self.skin_preference),
            ("EpilepsyWarning", self.epilepsy_warning),
            ("CountdownOffset", self.countdown_offset),
            ("SpecialStyle", self.special_style),
            ("WidescreenStoryboard", self.widescreen_storyboard),
            ("SampleMatchPlaybackRate", self.sample_match_playback_rate)
        ]

        option_lines: List[str] = [
            f"{option_tuple[0]}: {format_attribute(option_tuple[1])}"
            for option_tuple in option_tuples
            if option_tuple[1] is not None
        ]

        return '\n'.join(option_lines)

