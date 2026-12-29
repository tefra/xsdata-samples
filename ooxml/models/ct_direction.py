from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_direction_1 import StDirection1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtDirection:
    class Meta:
        name = "CT_Direction"

    val: StDirection1 = field(
        default=StDirection1.NORM,
        metadata={
            "type": "Attribute",
        },
    )
