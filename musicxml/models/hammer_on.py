from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.hammer_on_number import HammerOnNumber
from musicxml.models.hammer_on_placement import HammerOnPlacement
from musicxml.models.hammer_on_type import HammerOnType


@dataclass(kw_only=True)
class HammerOn:
    class Meta:
        name = "hammer-on"

    type_value: HammerOnType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    placement: HammerOnPlacement | None = field(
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
    number: HammerOnNumber = field(
        default=HammerOnNumber.VALUE_1,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
