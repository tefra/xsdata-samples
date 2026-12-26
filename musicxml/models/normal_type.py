from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class NormalType:
    class Meta:
        name = "normal-type"

    value: str = field()
