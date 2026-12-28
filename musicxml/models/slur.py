from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.slur_line_type import SlurLineType
from musicxml.models.slur_number import SlurNumber
from musicxml.models.slur_orientation import SlurOrientation
from musicxml.models.slur_placement import SlurPlacement
from musicxml.models.slur_type import SlurType


@dataclass(kw_only=True)
class Slur:
    class Meta:
        name = "slur"

    type_value: SlurType = field(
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
    orientation: SlurOrientation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: SlurPlacement | None = field(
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
    line_type: SlurLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
    number: SlurNumber = field(
        default=SlurNumber.VALUE_1,
        metadata={
            "type": "Attribute",
        },
    )
