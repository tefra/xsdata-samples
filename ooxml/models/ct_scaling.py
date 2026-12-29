from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_double import CtDouble
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_log_base import CtLogBase
from ooxml.models.ct_orientation import CtOrientation

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtScaling:
    class Meta:
        name = "CT_Scaling"

    log_base: CtLogBase | None = field(
        default=None,
        metadata={
            "name": "logBase",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    orientation: CtOrientation | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    max: CtDouble | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    min: CtDouble | None = field(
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
