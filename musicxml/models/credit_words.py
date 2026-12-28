from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.credit_words_dir import CreditWordsDir
from musicxml.models.credit_words_enclosure import CreditWordsEnclosure
from musicxml.models.credit_words_halign import CreditWordsHalign
from musicxml.models.credit_words_justify import CreditWordsJustify
from musicxml.models.credit_words_line_through import CreditWordsLineThrough
from musicxml.models.credit_words_overline import CreditWordsOverline
from musicxml.models.credit_words_space import CreditWordsSpace
from musicxml.models.credit_words_underline import CreditWordsUnderline
from musicxml.models.credit_words_valign import CreditWordsValign


@dataclass(kw_only=True)
class CreditWords:
    class Meta:
        name = "credit-words"

    justify: CreditWordsJustify | None = field(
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
    enclosure: CreditWordsEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: CreditWordsDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    space: CreditWordsSpace | None = field(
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
    line_through: CreditWordsLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: CreditWordsOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: CreditWordsUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: CreditWordsValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: CreditWordsHalign | None = field(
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
