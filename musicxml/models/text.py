from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.text_dir import TextDir
from musicxml.models.text_line_through import TextLineThrough
from musicxml.models.text_overline import TextOverline
from musicxml.models.text_underline import TextUnderline


@dataclass(kw_only=True)
class Text:
    class Meta:
        name = "text"

    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    dir: TextDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    letter_spacing: str | None = field(
        default=None,
        metadata={
            "name": "letter-spacing",
            "type": "Attribute",
        },
    )
    rotation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    line_through: TextLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: TextOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: TextUnderline | None = field(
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
    value: str = field()
