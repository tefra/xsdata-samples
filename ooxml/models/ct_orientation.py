from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_orientation_1 import StOrientation1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtOrientation:
    class Meta:
        name = "CT_Orientation"

    val: StOrientation1 = field(
        default=StOrientation1.MIN_MAX,
        metadata={
            "type": "Attribute",
        },
    )
