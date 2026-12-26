from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Tenths:
    class Meta:
        name = "tenths"

    value: str = field()
