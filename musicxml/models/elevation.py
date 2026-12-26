from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Elevation:
    class Meta:
        name = "elevation"

    value: str = field()
