from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SenzaMisura:
    class Meta:
        name = "senza-misura"

    value: str = field()
