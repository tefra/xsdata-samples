from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ax_pos import CtAxPos
from ooxml.models.ct_axis_unit import CtAxisUnit
from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_chart_lines import CtChartLines
from ooxml.models.ct_crosses import CtCrosses
from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_lbl_offset import CtLblOffset
from ooxml.models.ct_num_fmt_1 import CtNumFmt1
from ooxml.models.ct_scaling import CtScaling
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_tick_lbl_pos import CtTickLblPos
from ooxml.models.ct_tick_mark import CtTickMark
from ooxml.models.ct_time_unit import CtTimeUnit
from ooxml.models.ct_title import CtTitle
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDateAx:
    class Meta:
        name = "CT_DateAx"

    ax_id: CtUnsignedInt = field(
        metadata={
            "name": "axId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    scaling: CtScaling = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    delete: CtBoolean2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ax_pos: CtAxPos = field(
        metadata={
            "name": "axPos",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    major_gridlines: CtChartLines | None = field(
        default=None,
        metadata={
            "name": "majorGridlines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    minor_gridlines: CtChartLines | None = field(
        default=None,
        metadata={
            "name": "minorGridlines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    title: CtTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    num_fmt: CtNumFmt1 | None = field(
        default=None,
        metadata={
            "name": "numFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    major_tick_mark: CtTickMark | None = field(
        default=None,
        metadata={
            "name": "majorTickMark",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    minor_tick_mark: CtTickMark | None = field(
        default=None,
        metadata={
            "name": "minorTickMark",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    tick_lbl_pos: CtTickLblPos | None = field(
        default=None,
        metadata={
            "name": "tickLblPos",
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
    tx_pr: CtTextBody | None = field(
        default=None,
        metadata={
            "name": "txPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    cross_ax: CtUnsignedInt = field(
        metadata={
            "name": "crossAx",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    crosses_or_crosses_at: CtCrosses | CtDouble | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "crosses",
                    "type": CtCrosses,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
                {
                    "name": "crossesAt",
                    "type": CtDouble,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
                },
            ),
        },
    )
    auto: CtBoolean2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    lbl_offset: CtLblOffset | None = field(
        default=None,
        metadata={
            "name": "lblOffset",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    base_time_unit: CtTimeUnit | None = field(
        default=None,
        metadata={
            "name": "baseTimeUnit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    major_unit: CtAxisUnit | None = field(
        default=None,
        metadata={
            "name": "majorUnit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    major_time_unit: CtTimeUnit | None = field(
        default=None,
        metadata={
            "name": "majorTimeUnit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    minor_unit: CtAxisUnit | None = field(
        default=None,
        metadata={
            "name": "minorUnit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    minor_time_unit: CtTimeUnit | None = field(
        default=None,
        metadata={
            "name": "minorTimeUnit",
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
