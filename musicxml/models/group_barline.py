from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class GroupBarline:
    class Meta:
        name = "group-barline"

    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
