from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Voice:
    class Meta:
        name = "voice"

    value: str = field()
