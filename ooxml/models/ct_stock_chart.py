from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_chart_lines import CtChartLines
from ooxml.models.ct_dlbls import CtDlbls
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_line_ser import CtLineSer
from ooxml.models.ct_unsigned_int import CtUnsignedInt
from ooxml.models.ct_up_down_bars import CtUpDownBars

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtStockChart:
    class Meta:
        name = "CT_StockChart"

    ser: list[CtLineSer] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
            "min_occurs": 3,
            "max_occurs": 4,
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
    drop_lines: CtChartLines | None = field(
        default=None,
        metadata={
            "name": "dropLines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    hi_low_lines: CtChartLines | None = field(
        default=None,
        metadata={
            "name": "hiLowLines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    up_down_bars: CtUpDownBars | None = field(
        default=None,
        metadata={
            "name": "upDownBars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ax_id: list[CtUnsignedInt] = field(
        default_factory=list,
        metadata={
            "name": "axId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
            "min_occurs": 2,
            "max_occurs": 2,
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
