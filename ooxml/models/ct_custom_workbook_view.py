from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.st_comments import StComments
from ooxml.models.st_objects import StObjects

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomWorkbookView:
    class Meta:
        name = "CT_CustomWorkbookView"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    auto_update: bool = field(
        default=False,
        metadata={
            "name": "autoUpdate",
            "type": "Attribute",
        },
    )
    merge_interval: int | None = field(
        default=None,
        metadata={
            "name": "mergeInterval",
            "type": "Attribute",
        },
    )
    changes_saved_win: bool = field(
        default=False,
        metadata={
            "name": "changesSavedWin",
            "type": "Attribute",
        },
    )
    only_sync: bool = field(
        default=False,
        metadata={
            "name": "onlySync",
            "type": "Attribute",
        },
    )
    personal_view: bool = field(
        default=False,
        metadata={
            "name": "personalView",
            "type": "Attribute",
        },
    )
    include_print_settings: bool = field(
        default=True,
        metadata={
            "name": "includePrintSettings",
            "type": "Attribute",
        },
    )
    include_hidden_row_col: bool = field(
        default=True,
        metadata={
            "name": "includeHiddenRowCol",
            "type": "Attribute",
        },
    )
    maximized: bool = field(
        default=False,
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
    x_window: int = field(
        default=0,
        metadata={
            "name": "xWindow",
            "type": "Attribute",
        },
    )
    y_window: int = field(
        default=0,
        metadata={
            "name": "yWindow",
            "type": "Attribute",
        },
    )
    window_width: int = field(
        metadata={
            "name": "windowWidth",
            "type": "Attribute",
        }
    )
    window_height: int = field(
        metadata={
            "name": "windowHeight",
            "type": "Attribute",
        }
    )
    tab_ratio: int = field(
        default=600,
        metadata={
            "name": "tabRatio",
            "type": "Attribute",
        },
    )
    active_sheet_id: int = field(
        metadata={
            "name": "activeSheetId",
            "type": "Attribute",
        }
    )
    show_formula_bar: bool = field(
        default=True,
        metadata={
            "name": "showFormulaBar",
            "type": "Attribute",
        },
    )
    show_statusbar: bool = field(
        default=True,
        metadata={
            "name": "showStatusbar",
            "type": "Attribute",
        },
    )
    show_comments: StComments = field(
        default=StComments.COMM_INDICATOR,
        metadata={
            "name": "showComments",
            "type": "Attribute",
        },
    )
    show_objects: StObjects = field(
        default=StObjects.ALL,
        metadata={
            "name": "showObjects",
            "type": "Attribute",
        },
    )
