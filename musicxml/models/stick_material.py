from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StickMaterial:
    class Meta:
        name = "stick-material"

    value: str = field()
