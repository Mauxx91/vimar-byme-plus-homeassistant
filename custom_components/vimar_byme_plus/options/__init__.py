"""Section registry for the OptionsFlow."""

from .base import OptionsSection
from .climate_card import ClimateCardSection
from .counters import CountersSection
from .realtime import RealtimeSection
from .output_control import OutputControlSection

SECTIONS: tuple[type[OptionsSection], ...] = (
    ClimateCardSection,
    CountersSection,
    RealtimeSection,
    OutputControlSection,
)

__all__ = ["SECTIONS", "OptionsSection"]
