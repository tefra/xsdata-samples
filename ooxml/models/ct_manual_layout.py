from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_layout_mode import CtLayoutMode
from ooxml.models.ct_layout_target import CtLayoutTarget

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtManualLayout:
    class Meta:
        name = "CT_ManualLayout"

    layout_target: CtLayoutTarget | None = field(
        default=None,
        metadata={
            "name": "layoutTarget",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    x_mode: CtLayoutMode | None = field(
        default=None,
        metadata={
            "name": "xMode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    y_mode: CtLayoutMode | None = field(
        default=None,
        metadata={
            "name": "yMode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    w_mode: CtLayoutMode | None = field(
        default=None,
        metadata={
            "name": "wMode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    h_mode: CtLayoutMode | None = field(
        default=None,
        metadata={
            "name": "hMode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    x: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    y: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    w: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    h: CtDouble | None = field(
        default=None,
        metadata={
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
