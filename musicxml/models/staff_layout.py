from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.staff_distance import StaffDistance


@dataclass(kw_only=True)
class StaffLayout:
    class Meta:
        name = "staff-layout"

    number: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    staff_distance: StaffDistance | None = field(
        default=None,
        metadata={
            "name": "staff-distance",
            "type": "Element",
        },
    )
