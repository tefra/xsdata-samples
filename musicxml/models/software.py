from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Software:
    class Meta:
        name = "software"

    value: str = field()
