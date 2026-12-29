from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_sort_condition import CtSortCondition
from ooxml.models.st_sort_method import StSortMethod

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSortState:
    class Meta:
        name = "CT_SortState"

    sort_condition: list[CtSortCondition] = field(
        default_factory=list,
        metadata={
            "name": "sortCondition",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "max_occurs": 64,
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
    column_sort: bool = field(
        default=False,
        metadata={
            "name": "columnSort",
            "type": "Attribute",
        },
    )
    case_sensitive: bool = field(
        default=False,
        metadata={
            "name": "caseSensitive",
            "type": "Attribute",
        },
    )
    sort_method: StSortMethod = field(
        default=StSortMethod.NONE,
        metadata={
            "name": "sortMethod",
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
