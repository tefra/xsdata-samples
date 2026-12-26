from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Membrane:
    class Meta:
        name = "membrane"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
