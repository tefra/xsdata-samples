from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Millimeters:
    class Meta:
        name = "millimeters"

    value: str = field()
