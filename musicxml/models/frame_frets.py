from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class FrameFrets:
    class Meta:
        name = "frame-frets"

    value: str = field()
