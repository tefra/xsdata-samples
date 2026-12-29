from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_order import CtOrder
from ooxml.models.ct_period import CtPeriod
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_trendline_lbl import CtTrendlineLbl
from ooxml.models.ct_trendline_type import CtTrendlineType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTrendline:
    class Meta:
        name = "CT_Trendline"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    trendline_type: CtTrendlineType = field(
        metadata={
            "name": "trendlineType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    order: CtOrder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    period: CtPeriod | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    forward: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    backward: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    intercept: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    disp_rsqr: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "dispRSqr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    disp_eq: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "dispEq",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    trendline_lbl: CtTrendlineLbl | None = field(
        default=None,
        metadata={
            "name": "trendlineLbl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ext_lst: CtExtensionList1 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
