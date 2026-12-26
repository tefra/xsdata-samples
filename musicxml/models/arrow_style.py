from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ArrowStyle:
    class Meta:
        name = "arrow-style"

    value: str = field()
