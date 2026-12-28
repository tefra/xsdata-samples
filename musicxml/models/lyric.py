from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.elision import Elision
from musicxml.models.end_line import EndLine
from musicxml.models.end_paragraph import EndParagraph
from musicxml.models.extend import Extend
from musicxml.models.footnote import Footnote
from musicxml.models.humming import Humming
from musicxml.models.laughing import Laughing
from musicxml.models.level import Level
from musicxml.models.lyric_justify import LyricJustify
from musicxml.models.lyric_placement import LyricPlacement
from musicxml.models.lyric_print_object import LyricPrintObject
from musicxml.models.syllabic import Syllabic
from musicxml.models.text import Text


@dataclass(kw_only=True)
class Lyric:
    class Meta:
        name = "lyric"

    number: str | None = field(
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
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
    print_object: LyricPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: LyricPlacement | None = field(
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
    justify: LyricJustify | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    choice: list[Syllabic | Text | Elision | Extend | Laughing | Humming] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "syllabic",
                        "type": Syllabic,
                    },
                    {
                        "name": "text",
                        "type": Text,
                    },
                    {
                        "name": "elision",
                        "type": Elision,
                    },
                    {
                        "name": "extend",
                        "type": Extend,
                    },
                    {
                        "name": "laughing",
                        "type": Laughing,
                    },
                    {
                        "name": "humming",
                        "type": Humming,
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
    end_line: EndLine | None = field(
        default=None,
        metadata={
            "name": "end-line",
            "type": "Element",
        },
    )
    end_paragraph: EndParagraph | None = field(
        default=None,
        metadata={
            "name": "end-paragraph",
            "type": "Element",
        },
    )
    footnote: Footnote | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    level: Level | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
