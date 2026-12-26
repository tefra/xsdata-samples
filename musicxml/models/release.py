from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Release:
    class Meta:
        name = "release"

    offset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
