from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.tied_line_type import TiedLineType
from musicxml.models.tied_number import TiedNumber
from musicxml.models.tied_orientation import TiedOrientation
from musicxml.models.tied_placement import TiedPlacement
from musicxml.models.tied_type import TiedType


@dataclass(kw_only=True)
class Tied:
    class Meta:
        name = "tied"

    type_value: TiedType = field(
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
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bezier_offset2: str | None = field(
        default=None,
        metadata={
            "name": "bezier-offset2",
            "type": "Attribute",
        },
    )
    bezier_offset: str | None = field(
        default=None,
        metadata={
            "name": "bezier-offset",
            "type": "Attribute",
        },
    )
    bezier_y2: str | None = field(
        default=None,
        metadata={
            "name": "bezier-y2",
            "type": "Attribute",
        },
    )
    bezier_x2: str | None = field(
        default=None,
        metadata={
            "name": "bezier-x2",
            "type": "Attribute",
        },
    )
    bezier_y: str | None = field(
        default=None,
        metadata={
            "name": "bezier-y",
            "type": "Attribute",
        },
    )
    bezier_x: str | None = field(
        default=None,
        metadata={
            "name": "bezier-x",
            "type": "Attribute",
        },
    )
    orientation: TiedOrientation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: TiedPlacement | None = field(
        default=None,
        metadata={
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
    space_length: str | None = field(
        default=None,
        metadata={
            "name": "space-length",
            "type": "Attribute",
        },
    )
    dash_length: str | None = field(
        default=None,
        metadata={
            "name": "dash-length",
            "type": "Attribute",
        },
    )
    line_type: TiedLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
    number: TiedNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
