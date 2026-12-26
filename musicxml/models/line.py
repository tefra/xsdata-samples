from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Line:
    class Meta:
        name = "line"

    value: str = field()
