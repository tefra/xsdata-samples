from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class LineWidth:
    class Meta:
        name = "line-width"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str = field()
