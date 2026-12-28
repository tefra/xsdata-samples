from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.wedge_line_type import WedgeLineType
from musicxml.models.wedge_niente import WedgeNiente
from musicxml.models.wedge_number import WedgeNumber
from musicxml.models.wedge_type import WedgeType


@dataclass(kw_only=True)
class Wedge:
    class Meta:
        name = "wedge"

    type_value: WedgeType = field(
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
    line_type: WedgeLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
    niente: WedgeNiente | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    spread: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    number: WedgeNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
