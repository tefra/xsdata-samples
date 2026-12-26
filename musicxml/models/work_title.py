from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class WorkTitle:
    class Meta:
        name = "work-title"

    value: str = field()
