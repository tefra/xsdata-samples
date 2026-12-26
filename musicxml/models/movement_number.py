from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MovementNumber:
    class Meta:
        name = "movement-number"

    value: str = field()
