from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.duration import Duration
from musicxml.models.figure import Figure
from musicxml.models.figured_bass_halign import FiguredBassHalign
from musicxml.models.figured_bass_parentheses import FiguredBassParentheses
from musicxml.models.figured_bass_placement import FiguredBassPlacement
from musicxml.models.figured_bass_print_dot import FiguredBassPrintDot
from musicxml.models.figured_bass_print_lyric import FiguredBassPrintLyric
from musicxml.models.figured_bass_print_object import FiguredBassPrintObject
from musicxml.models.figured_bass_print_spacing import FiguredBassPrintSpacing
from musicxml.models.figured_bass_valign import FiguredBassValign
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level


@dataclass(kw_only=True)
class FiguredBass:
    class Meta:
        name = "figured-bass"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    parentheses: FiguredBassParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print_lyric: FiguredBassPrintLyric | None = field(
        default=None,
        metadata={
            "name": "print-lyric",
            "type": "Attribute",
        },
    )
    print_spacing: FiguredBassPrintSpacing | None = field(
        default=None,
        metadata={
            "name": "print-spacing",
            "type": "Attribute",
        },
    )
    print_dot: FiguredBassPrintDot | None = field(
        default=None,
        metadata={
            "name": "print-dot",
            "type": "Attribute",
        },
    )
    print_object: FiguredBassPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    placement: FiguredBassPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: FiguredBassValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: FiguredBassHalign | None = field(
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
    figure: list[Figure] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    duration: Duration | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    footnote: Footnote | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    level: Level | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
