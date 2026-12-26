from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.right_divider_halign import RightDividerHalign
from musicxml.models.right_divider_print_object import RightDividerPrintObject
from musicxml.models.right_divider_valign import RightDividerValign


@dataclass(kw_only=True)
class RightDivider:
    class Meta:
        name = "right-divider"

    print_object: RightDividerPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    valign: RightDividerValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: RightDividerHalign | None = field(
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
