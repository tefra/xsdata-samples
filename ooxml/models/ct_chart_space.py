from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_chart import CtChart
from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_external_data import CtExternalData
from ooxml.models.ct_pivot_source import CtPivotSource
from ooxml.models.ct_print_settings import CtPrintSettings
from ooxml.models.ct_protection import CtProtection
from ooxml.models.ct_rel_id import CtRelId
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_style_1 import CtStyle1
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_language_id import CtTextLanguageId

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtChartSpace:
    class Meta:
        name = "CT_ChartSpace"

    date1904: CtBoolean2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    lang: CtTextLanguageId | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    rounded_corners: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "roundedCorners",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    style: CtStyle1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    clr_map_ovr: CtColorMapping | None = field(
        default=None,
        metadata={
            "name": "clrMapOvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    pivot_source: CtPivotSource | None = field(
        default=None,
        metadata={
            "name": "pivotSource",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    protection: CtProtection | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    chart: CtChart = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    tx_pr: CtTextBody | None = field(
        default=None,
        metadata={
            "name": "txPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    external_data: CtExternalData | None = field(
        default=None,
        metadata={
            "name": "externalData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    print_settings: CtPrintSettings | None = field(
        default=None,
        metadata={
            "name": "printSettings",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    user_shapes: CtRelId | None = field(
        default=None,
        metadata={
            "name": "userShapes",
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
