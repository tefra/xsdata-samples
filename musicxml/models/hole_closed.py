from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.hole_closed_location import HoleClosedLocation


@dataclass(kw_only=True)
class HoleClosed:
    class Meta:
        name = "hole-closed"

    location: HoleClosedLocation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
