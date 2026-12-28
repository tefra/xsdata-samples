from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.assess_type import AssessType


@dataclass(kw_only=True)
class Assess:
    class Meta:
        name = "assess"

    type_value: AssessType = field(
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
    player: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
