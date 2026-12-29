from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_of_pie_type import StOfPieType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtOfPieType:
    class Meta:
        name = "CT_OfPieType"

    val: StOfPieType = field(
        default=StOfPieType.PIE,
        metadata={
            "type": "Attribute",
        },
    )
