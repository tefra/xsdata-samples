from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Instrument:
    class Meta:
        name = "instrument"

    id: str = field(
        metadata={
            "type": "Attribute",
            "idref": True,
        }
    )
