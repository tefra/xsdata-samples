from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.staccato_placement import StaccatoPlacement


@dataclass(kw_only=True)
class Staccato:
    class Meta:
        name = "staccato"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    placement: StaccatoPlacement | None = field(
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
