from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_multi_lvl_str_data import CtMultiLvlStrData

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtMultiLvlStrRef:
    class Meta:
        name = "CT_MultiLvlStrRef"

    f: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        }
    )
    multi_lvl_str_cache: CtMultiLvlStrData | None = field(
        default=None,
        metadata={
            "name": "multiLvlStrCache",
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
