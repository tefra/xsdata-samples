from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class WorkNumber:
    class Meta:
        name = "work-number"

    value: str = field()
