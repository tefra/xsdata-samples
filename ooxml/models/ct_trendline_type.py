from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_trendline_type import StTrendlineType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTrendlineType:
    class Meta:
        name = "CT_TrendlineType"

    val: StTrendlineType = field(
        default=StTrendlineType.LINEAR,
        metadata={
            "type": "Attribute",
        },
    )
