from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.credit_symbol_dir import CreditSymbolDir
from musicxml.models.credit_symbol_enclosure import CreditSymbolEnclosure
from musicxml.models.credit_symbol_halign import CreditSymbolHalign
from musicxml.models.credit_symbol_justify import CreditSymbolJustify
from musicxml.models.credit_symbol_line_through import CreditSymbolLineThrough
from musicxml.models.credit_symbol_overline import CreditSymbolOverline
from musicxml.models.credit_symbol_underline import CreditSymbolUnderline
from musicxml.models.credit_symbol_valign import CreditSymbolValign


@dataclass(kw_only=True)
class CreditSymbol:
    class Meta:
        name = "credit-symbol"

    justify: CreditSymbolJustify | None = field(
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
    enclosure: CreditSymbolEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: CreditSymbolDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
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
    line_through: CreditSymbolLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: CreditSymbolOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: CreditSymbolUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: CreditSymbolValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: CreditSymbolHalign | None = field(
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
