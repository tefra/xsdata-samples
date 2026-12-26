from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.ending_print_object import EndingPrintObject
from musicxml.models.ending_system import EndingSystem
from musicxml.models.ending_type import EndingType


@dataclass(kw_only=True)
class Ending:
    class Meta:
        name = "ending"

    number: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    text_y: str | None = field(
        default=None,
        metadata={
            "name": "text-y",
            "type": "Attribute",
        },
    )
    text_x: str | None = field(
        default=None,
        metadata={
            "name": "text-x",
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
    system: EndingSystem | None = field(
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
    print_object: EndingPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    type_value: EndingType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str = field()
