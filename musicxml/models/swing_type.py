from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SwingType:
    class Meta:
        name = "swing-type"

    value: str = field()
