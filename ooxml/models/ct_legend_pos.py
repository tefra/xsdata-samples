from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_legend_pos import StLegendPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLegendPos:
    class Meta:
        name = "CT_LegendPos"

    val: StLegendPos = field(
        default=StLegendPos.R,
        metadata={
            "type": "Attribute",
        },
    )
