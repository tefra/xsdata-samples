from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_bar_dir import CtBarDir
from ooxml.models.ct_bar_grouping import CtBarGrouping
from ooxml.models.ct_bar_ser import CtBarSer
from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_dlbls import CtDlbls
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_gap_amount import CtGapAmount
from ooxml.models.ct_shape_3 import CtShape3
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBar3Dchart:
    class Meta:
        name = "CT_Bar3DChart"

    bar_dir: CtBarDir = field(
        metadata={
            "name": "barDir",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    grouping: CtBarGrouping | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    vary_colors: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "varyColors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ser: list[CtBarSer] = field(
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
    gap_depth: CtGapAmount | None = field(
        default=None,
        metadata={
            "name": "gapDepth",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    shape: CtShape3 | None = field(
        default=None,
        metadata={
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
            "max_occurs": 3,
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
