from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.artificial import Artificial
from musicxml.models.base_pitch import BasePitch
from musicxml.models.harmonic_placement import HarmonicPlacement
from musicxml.models.harmonic_print_object import HarmonicPrintObject
from musicxml.models.natural import Natural
from musicxml.models.sounding_pitch import SoundingPitch
from musicxml.models.touching_pitch import TouchingPitch


@dataclass(kw_only=True)
class Harmonic:
    class Meta:
        name = "harmonic"

    print_object: HarmonicPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    placement: HarmonicPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    natural_or_artificial: Natural | Artificial | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "natural",
                    "type": Natural,
                },
                {
                    "name": "artificial",
                    "type": Artificial,
                },
            ),
        },
    )
    base_pitch_or_touching_pitch_or_sounding_pitch: (
        BasePitch | TouchingPitch | SoundingPitch | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "base-pitch",
                    "type": BasePitch,
                },
                {
                    "name": "touching-pitch",
                    "type": TouchingPitch,
                },
                {
                    "name": "sounding-pitch",
                    "type": SoundingPitch,
                },
            ),
        },
    )
