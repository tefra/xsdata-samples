from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_str_val import CtStrVal
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtStrData:
    class Meta:
        name = "CT_StrData"

    pt_count: CtUnsignedInt | None = field(
        default=None,
        metadata={
            "name": "ptCount",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    pt: list[CtStrVal] = field(
        default_factory=list,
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
