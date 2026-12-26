from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class KeyAccidental:
    class Meta:
        name = "key-accidental"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
