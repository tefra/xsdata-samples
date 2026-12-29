from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_shape import StShape

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtShape3:
    class Meta:
        name = "CT_Shape"

    val: StShape = field(
        default=StShape.BOX,
        metadata={
            "type": "Attribute",
        },
    )
