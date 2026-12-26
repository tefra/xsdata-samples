from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.harmon_closed_location import HarmonClosedLocation


@dataclass(kw_only=True)
class HarmonClosed:
    class Meta:
        name = "harmon-closed"

    location: HarmonClosedLocation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
