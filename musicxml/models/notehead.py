from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.notehead_filled import NoteheadFilled
from musicxml.models.notehead_parentheses import NoteheadParentheses


@dataclass(kw_only=True)
class Notehead:
    class Meta:
        name = "notehead"

    filled: NoteheadFilled | None = field(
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
    parentheses: NoteheadParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
