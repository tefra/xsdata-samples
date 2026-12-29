from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_filter_column import CtFilterColumn
from ooxml.models.ct_sort_state import CtSortState

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtAutoFilter:
    class Meta:
        name = "CT_AutoFilter"

    filter_column: list[CtFilterColumn] = field(
        default_factory=list,
        metadata={
            "name": "filterColumn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sort_state: CtSortState | None = field(
        default=None,
        metadata={
            "name": "sortState",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
