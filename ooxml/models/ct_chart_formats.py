from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_chart_format import CtChartFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartFormats:
    class Meta:
        name = "CT_ChartFormats"

    chart_format: list[CtChartFormat] = field(
        default_factory=list,
        metadata={
            "name": "chartFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
