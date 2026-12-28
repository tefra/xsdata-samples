from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.credit_image_halign import CreditImageHalign
from musicxml.models.credit_image_valign import CreditImageValign


@dataclass(kw_only=True)
class CreditImage:
    class Meta:
        name = "credit-image"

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
    valign: CreditImageValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: CreditImageHalign | None = field(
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
