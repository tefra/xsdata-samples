from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class InstrumentLink:
    class Meta:
        name = "instrument-link"

    id: str = field(
        metadata={
            "type": "Attribute",
            "idref": True,
        }
    )
