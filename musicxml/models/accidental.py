from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_bracket import AccidentalBracket
from musicxml.models.accidental_cautionary import AccidentalCautionary
from musicxml.models.accidental_editorial import AccidentalEditorial
from musicxml.models.accidental_parentheses import AccidentalParentheses
from musicxml.models.accidental_size import AccidentalSize


@dataclass(kw_only=True)
class Accidental:
    class Meta:
        name = "accidental"

    cautionary: AccidentalCautionary | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    smufl: str | None = field(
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
    size: AccidentalSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bracket: AccidentalBracket | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    parentheses: AccidentalParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    editorial: AccidentalEditorial | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
