from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_gap_amount import CtGapAmount
from ooxml.models.ct_up_down_bar import CtUpDownBar

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtUpDownBars:
    class Meta:
        name = "CT_UpDownBars"

    gap_width: CtGapAmount | None = field(
        default=None,
        metadata={
            "name": "gapWidth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    up_bars: CtUpDownBar | None = field(
        default=None,
        metadata={
            "name": "upBars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    down_bars: CtUpDownBar | None = field(
        default=None,
        metadata={
            "name": "downBars",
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
