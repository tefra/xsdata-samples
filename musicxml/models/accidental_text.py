from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_text_dir import AccidentalTextDir
from musicxml.models.accidental_text_enclosure import AccidentalTextEnclosure
from musicxml.models.accidental_text_halign import AccidentalTextHalign
from musicxml.models.accidental_text_justify import AccidentalTextJustify
from musicxml.models.accidental_text_line_through import (
    AccidentalTextLineThrough,
)
from musicxml.models.accidental_text_overline import AccidentalTextOverline
from musicxml.models.accidental_text_space import AccidentalTextSpace
from musicxml.models.accidental_text_underline import AccidentalTextUnderline
from musicxml.models.accidental_text_valign import AccidentalTextValign


@dataclass(kw_only=True)
class AccidentalText:
    class Meta:
        name = "accidental-text"

    justify: AccidentalTextJustify | None = field(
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
    enclosure: AccidentalTextEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: AccidentalTextDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: AccidentalTextSpace | None = field(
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
    line_through: AccidentalTextLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: AccidentalTextOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: AccidentalTextUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: AccidentalTextValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: AccidentalTextHalign | None = field(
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
