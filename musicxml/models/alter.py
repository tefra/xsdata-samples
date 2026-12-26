from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Alter:
    class Meta:
        name = "alter"

    value: str = field()
