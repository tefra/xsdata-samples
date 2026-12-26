from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ExceptVoice:
    class Meta:
        name = "except-voice"

    value: str = field()
