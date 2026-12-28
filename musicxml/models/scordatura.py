from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accord import Accord


@dataclass(kw_only=True)
class Scordatura:
    class Meta:
        name = "scordatura"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    accord: list[Accord] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
