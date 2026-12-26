from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.display_text_dir import DisplayTextDir
from musicxml.models.display_text_enclosure import DisplayTextEnclosure
from musicxml.models.display_text_halign import DisplayTextHalign
from musicxml.models.display_text_justify import DisplayTextJustify
from musicxml.models.display_text_line_through import DisplayTextLineThrough
from musicxml.models.display_text_overline import DisplayTextOverline
from musicxml.models.display_text_space import DisplayTextSpace
from musicxml.models.display_text_underline import DisplayTextUnderline
from musicxml.models.display_text_valign import DisplayTextValign


@dataclass(kw_only=True)
class DisplayText:
    class Meta:
        name = "display-text"

    justify: DisplayTextJustify | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    enclosure: DisplayTextEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: DisplayTextDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: DisplayTextSpace | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    line_height: str | None = field(
        default=None,
        metadata={
            "name": "line-height",
            "type": "Attribute",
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
    line_through: DisplayTextLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: DisplayTextOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: DisplayTextUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: DisplayTextValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: DisplayTextHalign | None = field(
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
    value: str = field()
