from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGeomGuide:
    class Meta:
        name = "CT_GeomGuide"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    fmla: str = field(
        metadata={
            "type": "Attribute",
        }
    )
