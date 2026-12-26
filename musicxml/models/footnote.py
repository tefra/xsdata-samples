from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.footnote_dir import FootnoteDir
from musicxml.models.footnote_enclosure import FootnoteEnclosure
from musicxml.models.footnote_halign import FootnoteHalign
from musicxml.models.footnote_justify import FootnoteJustify
from musicxml.models.footnote_line_through import FootnoteLineThrough
from musicxml.models.footnote_overline import FootnoteOverline
from musicxml.models.footnote_space import FootnoteSpace
from musicxml.models.footnote_underline import FootnoteUnderline
from musicxml.models.footnote_valign import FootnoteValign


@dataclass(kw_only=True)
class Footnote:
    class Meta:
        name = "footnote"

    justify: FootnoteJustify | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    enclosure: FootnoteEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: FootnoteDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: FootnoteSpace | None = field(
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
    line_through: FootnoteLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: FootnoteOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: FootnoteUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: FootnoteValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: FootnoteHalign | None = field(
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
