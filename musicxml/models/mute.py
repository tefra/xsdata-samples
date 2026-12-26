from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Mute:
    class Meta:
        name = "mute"

    value: str = field()
