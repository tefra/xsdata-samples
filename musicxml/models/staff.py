from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Staff:
    class Meta:
        name = "staff"

    value: str = field()
