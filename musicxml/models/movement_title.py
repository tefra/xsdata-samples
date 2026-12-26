from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MovementTitle:
    class Meta:
        name = "movement-title"

    value: str = field()
