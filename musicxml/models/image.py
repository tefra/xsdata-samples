from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.image_halign import ImageHalign
from musicxml.models.image_valign import ImageValign


@dataclass(kw_only=True)
class Image:
    class Meta:
        name = "image"

    source: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    valign: ImageValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: ImageHalign | None = field(
        default=None,
        metadata={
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
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    height: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
