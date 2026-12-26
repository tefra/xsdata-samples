from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class BendAlter:
    class Meta:
        name = "bend-alter"

    value: str = field()
