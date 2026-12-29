from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtDashStop:
    class Meta:
        name = "CT_DashStop"

    d: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    sp: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
