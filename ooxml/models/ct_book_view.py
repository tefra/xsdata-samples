from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.st_visibility import StVisibility

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBookView:
    class Meta:
        name = "CT_BookView"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    visibility: StVisibility = field(
        default=StVisibility.VISIBLE,
        metadata={
            "type": "Attribute",
        },
    )
    minimized: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show_horizontal_scroll: bool = field(
        default=True,
        metadata={
            "name": "showHorizontalScroll",
            "type": "Attribute",
        },
    )
    show_vertical_scroll: bool = field(
        default=True,
        metadata={
            "name": "showVerticalScroll",
            "type": "Attribute",
        },
    )
    show_sheet_tabs: bool = field(
        default=True,
        metadata={
            "name": "showSheetTabs",
            "type": "Attribute",
        },
    )
    x_window: int | None = field(
        default=None,
        metadata={
            "name": "xWindow",
            "type": "Attribute",
        },
    )
    y_window: int | None = field(
        default=None,
        metadata={
            "name": "yWindow",
            "type": "Attribute",
        },
    )
    window_width: int | None = field(
        default=None,
        metadata={
            "name": "windowWidth",
            "type": "Attribute",
        },
    )
    window_height: int | None = field(
        default=None,
        metadata={
            "name": "windowHeight",
            "type": "Attribute",
        },
    )
    tab_ratio: int = field(
        default=600,
        metadata={
            "name": "tabRatio",
            "type": "Attribute",
        },
    )
    first_sheet: int = field(
        default=0,
        metadata={
            "name": "firstSheet",
            "type": "Attribute",
        },
    )
    active_tab: int = field(
        default=0,
        metadata={
            "name": "activeTab",
            "type": "Attribute",
        },
    )
    auto_filter_date_grouping: bool = field(
        default=True,
        metadata={
            "name": "autoFilterDateGrouping",
            "type": "Attribute",
        },
    )
