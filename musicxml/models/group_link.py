from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class GroupLink:
    class Meta:
        name = "group-link"

    value: str = field()
