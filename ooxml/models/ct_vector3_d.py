from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtVector3D:
    class Meta:
        name = "CT_Vector3D"

    dx: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    dy: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    dz: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
