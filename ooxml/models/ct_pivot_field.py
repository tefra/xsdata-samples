from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_sort_scope import CtAutoSortScope
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_items import CtItems
from ooxml.models.st_axis import StAxis
from ooxml.models.st_field_sort_type import StFieldSortType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotField:
    class Meta:
        name = "CT_PivotField"

    items: CtItems | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    auto_sort_scope: CtAutoSortScope | None = field(
        default=None,
        metadata={
            "name": "autoSortScope",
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
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    axis: StAxis | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    data_field: bool = field(
        default=False,
        metadata={
            "name": "dataField",
            "type": "Attribute",
        },
    )
    subtotal_caption: str | None = field(
        default=None,
        metadata={
            "name": "subtotalCaption",
            "type": "Attribute",
        },
    )
    show_drop_downs: bool = field(
        default=True,
        metadata={
            "name": "showDropDowns",
            "type": "Attribute",
        },
    )
    hidden_level: bool = field(
        default=False,
        metadata={
            "name": "hiddenLevel",
            "type": "Attribute",
        },
    )
    unique_member_property: str | None = field(
        default=None,
        metadata={
            "name": "uniqueMemberProperty",
            "type": "Attribute",
        },
    )
    compact: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    all_drilled: bool = field(
        default=False,
        metadata={
            "name": "allDrilled",
            "type": "Attribute",
        },
    )
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
    outline: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    subtotal_top: bool = field(
        default=True,
        metadata={
            "name": "subtotalTop",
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
    multiple_item_selection_allowed: bool = field(
        default=False,
        metadata={
            "name": "multipleItemSelectionAllowed",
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
        default=True,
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
    show_all: bool = field(
        default=True,
        metadata={
            "name": "showAll",
            "type": "Attribute",
        },
    )
    insert_blank_row: bool = field(
        default=False,
        metadata={
            "name": "insertBlankRow",
            "type": "Attribute",
        },
    )
    server_field: bool = field(
        default=False,
        metadata={
            "name": "serverField",
            "type": "Attribute",
        },
    )
    insert_page_break: bool = field(
        default=False,
        metadata={
            "name": "insertPageBreak",
            "type": "Attribute",
        },
    )
    auto_show: bool = field(
        default=False,
        metadata={
            "name": "autoShow",
            "type": "Attribute",
        },
    )
    top_auto_show: bool = field(
        default=True,
        metadata={
            "name": "topAutoShow",
            "type": "Attribute",
        },
    )
    hide_new_items: bool = field(
        default=False,
        metadata={
            "name": "hideNewItems",
            "type": "Attribute",
        },
    )
    measure_filter: bool = field(
        default=False,
        metadata={
            "name": "measureFilter",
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
    item_page_count: int = field(
        default=10,
        metadata={
            "name": "itemPageCount",
            "type": "Attribute",
        },
    )
    sort_type: StFieldSortType = field(
        default=StFieldSortType.MANUAL,
        metadata={
            "name": "sortType",
            "type": "Attribute",
        },
    )
    data_source_sort: bool | None = field(
        default=None,
        metadata={
            "name": "dataSourceSort",
            "type": "Attribute",
        },
    )
    non_auto_sort_default: bool = field(
        default=False,
        metadata={
            "name": "nonAutoSortDefault",
            "type": "Attribute",
        },
    )
    rank_by: int | None = field(
        default=None,
        metadata={
            "name": "rankBy",
            "type": "Attribute",
        },
    )
    default_subtotal: bool = field(
        default=True,
        metadata={
            "name": "defaultSubtotal",
            "type": "Attribute",
        },
    )
    sum_subtotal: bool = field(
        default=False,
        metadata={
            "name": "sumSubtotal",
            "type": "Attribute",
        },
    )
    count_asubtotal: bool = field(
        default=False,
        metadata={
            "name": "countASubtotal",
            "type": "Attribute",
        },
    )
    avg_subtotal: bool = field(
        default=False,
        metadata={
            "name": "avgSubtotal",
            "type": "Attribute",
        },
    )
    max_subtotal: bool = field(
        default=False,
        metadata={
            "name": "maxSubtotal",
            "type": "Attribute",
        },
    )
    min_subtotal: bool = field(
        default=False,
        metadata={
            "name": "minSubtotal",
            "type": "Attribute",
        },
    )
    product_subtotal: bool = field(
        default=False,
        metadata={
            "name": "productSubtotal",
            "type": "Attribute",
        },
    )
    count_subtotal: bool = field(
        default=False,
        metadata={
            "name": "countSubtotal",
            "type": "Attribute",
        },
    )
    std_dev_subtotal: bool = field(
        default=False,
        metadata={
            "name": "stdDevSubtotal",
            "type": "Attribute",
        },
    )
    std_dev_psubtotal: bool = field(
        default=False,
        metadata={
            "name": "stdDevPSubtotal",
            "type": "Attribute",
        },
    )
    var_subtotal: bool = field(
        default=False,
        metadata={
            "name": "varSubtotal",
            "type": "Attribute",
        },
    )
    var_psubtotal: bool = field(
        default=False,
        metadata={
            "name": "varPSubtotal",
            "type": "Attribute",
        },
    )
    show_prop_cell: bool = field(
        default=False,
        metadata={
            "name": "showPropCell",
            "type": "Attribute",
        },
    )
    show_prop_tip: bool = field(
        default=False,
        metadata={
            "name": "showPropTip",
            "type": "Attribute",
        },
    )
    show_prop_as_caption: bool = field(
        default=False,
        metadata={
            "name": "showPropAsCaption",
            "type": "Attribute",
        },
    )
    default_attribute_drill_state: bool = field(
        default=False,
        metadata={
            "name": "defaultAttributeDrillState",
            "type": "Attribute",
        },
    )
