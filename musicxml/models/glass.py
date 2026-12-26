from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Glass:
    class Meta:
        name = "glass"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
