from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_member_properties import CtMemberProperties
from ooxml.models.ct_members import CtMembers

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotHierarchy:
    class Meta:
        name = "CT_PivotHierarchy"

    mps: CtMemberProperties | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    members: list[CtMembers] = field(
        default_factory=list,
        metadata={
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
    outline: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    multiple_item_selection_allowed: bool = field(
        default=False,
        metadata={
            "name": "multipleItemSelectionAllowed",
            "type": "Attribute",
        },
    )
    subtotal_top: bool = field(
        default=False,
        metadata={
            "name": "subtotalTop",
            "type": "Attribute",
        },
    )
    show_in_field_list: bool = field(
        default=True,
        metadata={
            "name": "showInFieldList",
            "type": "Attribute",
        },
    )
    drag_to_row: bool = field(
        default=True,
        metadata={
            "name": "dragToRow",
            "type": "Attribute",
        },
    )
    drag_to_col: bool = field(
        default=True,
        metadata={
            "name": "dragToCol",
            "type": "Attribute",
        },
    )
    drag_to_page: bool = field(
        default=True,
        metadata={
            "name": "dragToPage",
            "type": "Attribute",
        },
    )
    drag_to_data: bool = field(
        default=False,
        metadata={
            "name": "dragToData",
            "type": "Attribute",
        },
    )
    drag_off: bool = field(
        default=True,
        metadata={
            "name": "dragOff",
            "type": "Attribute",
        },
    )
    include_new_items_in_filter: bool = field(
        default=False,
        metadata={
            "name": "includeNewItemsInFilter",
            "type": "Attribute",
        },
    )
    caption: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
