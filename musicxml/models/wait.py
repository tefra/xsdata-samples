from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Wait:
    class Meta:
        name = "wait"

    player: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
