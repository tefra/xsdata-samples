from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPositivePercentage:
    class Meta:
        name = "CT_PositivePercentage"

    val: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
