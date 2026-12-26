from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class KeyStep:
    class Meta:
        name = "key-step"

    value: str = field()
