from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Bookmark:
    class Meta:
        name = "bookmark"

    id: str = field(
        metadata={
            "type": "Attribute",
            "id": True,
        }
    )
    position: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    element: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
