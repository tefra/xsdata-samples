from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.cancel_location import CancelLocation


@dataclass(kw_only=True)
class Cancel:
    class Meta:
        name = "cancel"

    location: CancelLocation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
