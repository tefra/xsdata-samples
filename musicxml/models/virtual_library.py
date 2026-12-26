from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class VirtualLibrary:
    class Meta:
        name = "virtual-library"

    value: str = field()
