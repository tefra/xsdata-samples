from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.clef_additional import ClefAdditional
from musicxml.models.clef_after_barline import ClefAfterBarline
from musicxml.models.clef_octave_change import ClefOctaveChange
from musicxml.models.clef_print_object import ClefPrintObject
from musicxml.models.clef_size import ClefSize
from musicxml.models.line import Line
from musicxml.models.sign import Sign


@dataclass(kw_only=True)
class Clef:
    class Meta:
        name = "clef"

    number: str | None = field(
        default=None,
        metadata={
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
    print_object: ClefPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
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
    after_barline: ClefAfterBarline | None = field(
        default=None,
        metadata={
            "name": "after-barline",
            "type": "Attribute",
        },
    )
    size: ClefSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    additional: ClefAdditional | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sign: Sign = field(
        metadata={
            "type": "Element",
        }
    )
    line: Line | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    clef_octave_change: ClefOctaveChange | None = field(
        default=None,
        metadata={
            "name": "clef-octave-change",
            "type": "Element",
        },
    )
