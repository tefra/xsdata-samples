from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bracket_line_end import BracketLineEnd
from musicxml.models.bracket_line_type import BracketLineType
from musicxml.models.bracket_number import BracketNumber
from musicxml.models.bracket_type import BracketType


@dataclass(kw_only=True)
class Bracket:
    class Meta:
        name = "bracket"

    type_value: BracketType = field(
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
    line_type: BracketLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
    end_length: str | None = field(
        default=None,
        metadata={
            "name": "end-length",
            "type": "Attribute",
        },
    )
    line_end: BracketLineEnd = field(
        metadata={
            "name": "line-end",
            "type": "Attribute",
        }
    )
    number: BracketNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
