from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Timpani:
    class Meta:
        name = "timpani"

    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
