from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class FrameStrings:
    class Meta:
        name = "frame-strings"

    value: str = field()
