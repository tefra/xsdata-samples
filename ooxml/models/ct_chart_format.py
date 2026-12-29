from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_area import CtPivotArea

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartFormat:
    class Meta:
        name = "CT_ChartFormat"

    pivot_area: CtPivotArea = field(
        metadata={
            "name": "pivotArea",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    chart: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    format: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    series: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
