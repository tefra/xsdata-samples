from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.tie_type import TieType


@dataclass(kw_only=True)
class Tie:
    class Meta:
        name = "tie"

    type_value: TieType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
