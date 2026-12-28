from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.words_dir import WordsDir
from musicxml.models.words_enclosure import WordsEnclosure
from musicxml.models.words_halign import WordsHalign
from musicxml.models.words_justify import WordsJustify
from musicxml.models.words_line_through import WordsLineThrough
from musicxml.models.words_overline import WordsOverline
from musicxml.models.words_space import WordsSpace
from musicxml.models.words_underline import WordsUnderline
from musicxml.models.words_valign import WordsValign


@dataclass(kw_only=True)
class Words:
    class Meta:
        name = "words"

    justify: WordsJustify | None = field(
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
    enclosure: WordsEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: WordsDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: WordsSpace | None = field(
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
    line_through: WordsLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: WordsOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: WordsUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: WordsValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: WordsHalign | None = field(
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
