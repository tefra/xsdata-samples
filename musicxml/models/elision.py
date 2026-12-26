from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Elision:
    class Meta:
        name = "elision"

    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    smufl: str | None = field(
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
