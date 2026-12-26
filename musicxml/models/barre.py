from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.barre_type import BarreType


@dataclass(kw_only=True)
class Barre:
    class Meta:
        name = "barre"

    type_value: BarreType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
