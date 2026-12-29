from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_chart_lines import CtChartLines
from ooxml.models.ct_cust_split import CtCustSplit
from ooxml.models.ct_dlbls import CtDlbls
from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_gap_amount import CtGapAmount
from ooxml.models.ct_of_pie_type import CtOfPieType
from ooxml.models.ct_pie_ser import CtPieSer
from ooxml.models.ct_second_pie_size import CtSecondPieSize
from ooxml.models.ct_split_type import CtSplitType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtOfPieChart:
    class Meta:
        name = "CT_OfPieChart"

    of_pie_type: CtOfPieType = field(
        metadata={
            "name": "ofPieType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    vary_colors: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "varyColors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ser: list[CtPieSer] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    d_lbls: CtDlbls | None = field(
        default=None,
        metadata={
            "name": "dLbls",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    gap_width: CtGapAmount | None = field(
        default=None,
        metadata={
            "name": "gapWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    split_type: CtSplitType | None = field(
        default=None,
        metadata={
            "name": "splitType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    split_pos: CtDouble | None = field(
        default=None,
        metadata={
            "name": "splitPos",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    cust_split: CtCustSplit | None = field(
        default=None,
        metadata={
            "name": "custSplit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    second_pie_size: CtSecondPieSize | None = field(
        default=None,
        metadata={
            "name": "secondPieSize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ser_lines: list[CtChartLines] = field(
        default_factory=list,
        metadata={
            "name": "serLines",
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
