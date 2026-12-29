from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_chart_space import CtChartSpace

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class ChartSpace(CtChartSpace):
    class Meta:
        name = "chartSpace"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/chart"
