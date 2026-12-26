from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Wood:
    class Meta:
        name = "wood"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
