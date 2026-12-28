from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.symbol_dir import SymbolDir
from musicxml.models.symbol_enclosure import SymbolEnclosure
from musicxml.models.symbol_halign import SymbolHalign
from musicxml.models.symbol_justify import SymbolJustify
from musicxml.models.symbol_line_through import SymbolLineThrough
from musicxml.models.symbol_overline import SymbolOverline
from musicxml.models.symbol_underline import SymbolUnderline
from musicxml.models.symbol_valign import SymbolValign


@dataclass(kw_only=True)
class Symbol:
    class Meta:
        name = "symbol"

    justify: SymbolJustify | None = field(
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
    enclosure: SymbolEnclosure | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dir: SymbolDir | None = field(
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
    line_through: SymbolLineThrough | None = field(
        default=None,
        metadata={
            "name": "line-through",
            "type": "Attribute",
        },
    )
    overline: SymbolOverline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    underline: SymbolUnderline | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: SymbolValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: SymbolHalign | None = field(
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
