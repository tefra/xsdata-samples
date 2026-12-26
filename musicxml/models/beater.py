from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.beater_tip import BeaterTip


@dataclass(kw_only=True)
class Beater:
    class Meta:
        name = "beater"

    tip: BeaterTip | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
