from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_dlbls import CtDlbls
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_first_slice_ang import CtFirstSliceAng
from ooxml.models.ct_hole_size import CtHoleSize
from ooxml.models.ct_pie_ser import CtPieSer

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDoughnutChart:
    class Meta:
        name = "CT_DoughnutChart"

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
    first_slice_ang: CtFirstSliceAng | None = field(
        default=None,
        metadata={
            "name": "firstSliceAng",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    hole_size: CtHoleSize | None = field(
        default=None,
        metadata={
            "name": "holeSize",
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
