from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_mark_bracket import AccidentalMarkBracket
from musicxml.models.accidental_mark_parentheses import (
    AccidentalMarkParentheses,
)
from musicxml.models.accidental_mark_placement import AccidentalMarkPlacement
from musicxml.models.accidental_mark_size import AccidentalMarkSize


@dataclass(kw_only=True)
class AccidentalMark:
    class Meta:
        name = "accidental-mark"

    parentheses: AccidentalMarkParentheses | None = field(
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
    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: AccidentalMarkPlacement | None = field(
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
    size: AccidentalMarkSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bracket: AccidentalMarkBracket | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
