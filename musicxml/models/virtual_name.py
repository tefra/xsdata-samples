from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class VirtualName:
    class Meta:
        name = "virtual-name"

    value: str = field()
