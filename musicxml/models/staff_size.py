from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StaffSize:
    class Meta:
        name = "staff-size"

    scaling: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
