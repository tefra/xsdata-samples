from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.level_bracket import LevelBracket
from musicxml.models.level_parentheses import LevelParentheses
from musicxml.models.level_reference import LevelReference
from musicxml.models.level_size import LevelSize
from musicxml.models.level_type import LevelType


@dataclass(kw_only=True)
class Level:
    class Meta:
        name = "level"

    reference: LevelReference | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    size: LevelSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bracket: LevelBracket | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    parentheses: LevelParentheses | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: LevelType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    value: str = field()
