from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Volume:
    class Meta:
        name = "volume"

    value: str = field()
