from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SwingStyle:
    class Meta:
        name = "swing-style"

    value: str = field()
