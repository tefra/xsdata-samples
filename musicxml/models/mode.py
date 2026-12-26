from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Mode:
    class Meta:
        name = "mode"

    value: str = field()
