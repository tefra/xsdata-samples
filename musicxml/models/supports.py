from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.supports_type import SupportsType


@dataclass(kw_only=True)
class Supports:
    class Meta:
        name = "supports"

    type_value: SupportsType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    attribute: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    element: str = field(
        metadata={
            "type": "Attribute",
        }
    )
