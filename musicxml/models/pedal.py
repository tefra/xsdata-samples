from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.pedal_abbreviated import PedalAbbreviated
from musicxml.models.pedal_halign import PedalHalign
from musicxml.models.pedal_line import PedalLine
from musicxml.models.pedal_number import PedalNumber
from musicxml.models.pedal_sign import PedalSign
from musicxml.models.pedal_type import PedalType
from musicxml.models.pedal_valign import PedalValign


@dataclass(kw_only=True)
class Pedal:
    class Meta:
        name = "pedal"

    type_value: PedalType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    valign: PedalValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: PedalHalign | None = field(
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
    abbreviated: PedalAbbreviated | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sign: PedalSign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    line: PedalLine | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    number: PedalNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
