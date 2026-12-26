from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StaffType:
    class Meta:
        name = "staff-type"

    value: str = field()
