from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class StickLocation:
    class Meta:
        name = "stick-location"

    value: str = field()
