from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Sign:
    class Meta:
        name = "sign"

    value: str = field()
