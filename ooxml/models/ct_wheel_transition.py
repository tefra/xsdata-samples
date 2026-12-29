from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtWheelTransition:
    class Meta:
        name = "CT_WheelTransition"

    spokes: int = field(
        default=4,
        metadata={
            "type": "Attribute",
        },
    )
