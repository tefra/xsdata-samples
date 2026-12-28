from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.measure import Measure


@dataclass(kw_only=True)
class Part:
    class Meta:
        name = "part"

    id: str = field(
        metadata={
            "type": "Attribute",
            "idref": True,
        }
    )
    measure: list[Measure] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
