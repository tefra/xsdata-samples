from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.kind_bracket_degrees import KindBracketDegrees
from musicxml.models.kind_halign import KindHalign
from musicxml.models.kind_parentheses_degrees import KindParenthesesDegrees
from musicxml.models.kind_stack_degrees import KindStackDegrees
from musicxml.models.kind_use_symbols import KindUseSymbols
from musicxml.models.kind_valign import KindValign


@dataclass(kw_only=True)
class Kind:
    class Meta:
        name = "kind"

    use_symbols: KindUseSymbols | None = field(
        default=None,
        metadata={
            "name": "use-symbols",
            "type": "Attribute",
        },
    )
    valign: KindValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: KindHalign | None = field(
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
    bracket_degrees: KindBracketDegrees | None = field(
        default=None,
        metadata={
            "name": "bracket-degrees",
            "type": "Attribute",
        },
    )
    parentheses_degrees: KindParenthesesDegrees | None = field(
        default=None,
        metadata={
            "name": "parentheses-degrees",
            "type": "Attribute",
        },
    )
    stack_degrees: KindStackDegrees | None = field(
        default=None,
        metadata={
            "name": "stack-degrees",
            "type": "Attribute",
        },
    )
    text: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
