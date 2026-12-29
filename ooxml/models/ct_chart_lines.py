from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_shape_properties import CtShapeProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtChartLines:
    class Meta:
        name = "CT_ChartLines"

    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
