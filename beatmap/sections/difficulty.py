from dataclasses import dataclass
from decimal import Decimal

from .section import Section

@dataclass
class Difficulty(Section):
    h_p_drain_rate: Decimal
    circle_size: Decimal
    overall_difficulty: Decimal
    approach_rate: Decimal
    slider_multiplier: Decimal
    slider_tick_rate: Decimal

