from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StaffLines:
    class Meta:
        name = "staff-lines"

    value: str = field()
