from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StaffDistance:
    class Meta:
        name = "staff-distance"

    value: str = field()
