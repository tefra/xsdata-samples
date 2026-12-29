from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_pivot_area import CtPivotArea
from ooxml.models.st_format_action import StFormatAction

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFormat:
    class Meta:
        name = "CT_Format"

    pivot_area: CtPivotArea = field(
        metadata={
            "name": "pivotArea",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    action: StFormatAction = field(
        default=StFormatAction.FORMATTING,
        metadata={
            "type": "Attribute",
        },
    )
    dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dxfId",
            "type": "Attribute",
        },
    )
