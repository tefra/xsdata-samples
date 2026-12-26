from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Group:
    class Meta:
        name = "group"

    value: str = field()
