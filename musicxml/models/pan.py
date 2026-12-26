from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Pan:
    class Meta:
        name = "pan"

    value: str = field()
