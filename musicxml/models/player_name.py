from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class PlayerName:
    class Meta:
        name = "player-name"

    value: str = field()
