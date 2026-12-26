from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.hole_closed import HoleClosed
from musicxml.models.hole_placement import HolePlacement
from musicxml.models.hole_shape import HoleShape
from musicxml.models.hole_type import HoleType


@dataclass(kw_only=True)
class Hole:
    class Meta:
        name = "hole"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    placement: HolePlacement | None = field(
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
    hole_type: HoleType | None = field(
        default=None,
        metadata={
            "name": "hole-type",
            "type": "Element",
        },
    )
    hole_closed: HoleClosed = field(
        metadata={
            "name": "hole-closed",
            "type": "Element",
        }
    )
    hole_shape: HoleShape | None = field(
        default=None,
        metadata={
            "name": "hole-shape",
            "type": "Element",
        },
    )
