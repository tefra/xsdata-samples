from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_pane import CtPane
from ooxml.models.ct_pivot_selection import CtPivotSelection
from ooxml.models.ct_selection import CtSelection
from ooxml.models.st_sheet_view_type import StSheetViewType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetView:
    class Meta:
        name = "CT_SheetView"

    pane: CtPane | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    selection: list[CtSelection] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "max_occurs": 4,
        },
    )
    pivot_selection: list[CtPivotSelection] = field(
        default_factory=list,
        metadata={
            "name": "pivotSelection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "max_occurs": 4,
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
    window_protection: bool = field(
        default=False,
        metadata={
            "name": "windowProtection",
            "type": "Attribute",
        },
    )
    show_formulas: bool = field(
        default=False,
        metadata={
            "name": "showFormulas",
            "type": "Attribute",
        },
    )
    show_grid_lines: bool = field(
        default=True,
        metadata={
            "name": "showGridLines",
            "type": "Attribute",
        },
    )
    show_row_col_headers: bool = field(
        default=True,
        metadata={
            "name": "showRowColHeaders",
            "type": "Attribute",
        },
    )
    show_zeros: bool = field(
        default=True,
        metadata={
            "name": "showZeros",
            "type": "Attribute",
        },
    )
    right_to_left: bool = field(
        default=False,
        metadata={
            "name": "rightToLeft",
            "type": "Attribute",
        },
    )
    tab_selected: bool = field(
        default=False,
        metadata={
            "name": "tabSelected",
            "type": "Attribute",
        },
    )
    show_ruler: bool = field(
        default=True,
        metadata={
            "name": "showRuler",
            "type": "Attribute",
        },
    )
    show_outline_symbols: bool = field(
        default=True,
        metadata={
            "name": "showOutlineSymbols",
            "type": "Attribute",
        },
    )
    default_grid_color: bool = field(
        default=True,
        metadata={
            "name": "defaultGridColor",
            "type": "Attribute",
        },
    )
    show_white_space: bool = field(
        default=True,
        metadata={
            "name": "showWhiteSpace",
            "type": "Attribute",
        },
    )
    view: StSheetViewType = field(
        default=StSheetViewType.NORMAL,
        metadata={
            "type": "Attribute",
        },
    )
    top_left_cell: str | None = field(
        default=None,
        metadata={
            "name": "topLeftCell",
            "type": "Attribute",
        },
    )
    color_id: int = field(
        default=64,
        metadata={
            "name": "colorId",
            "type": "Attribute",
        },
    )
    zoom_scale: int = field(
        default=100,
        metadata={
            "name": "zoomScale",
            "type": "Attribute",
        },
    )
    zoom_scale_normal: int = field(
        default=0,
        metadata={
            "name": "zoomScaleNormal",
            "type": "Attribute",
        },
    )
    zoom_scale_sheet_layout_view: int = field(
        default=0,
        metadata={
            "name": "zoomScaleSheetLayoutView",
            "type": "Attribute",
        },
    )
    zoom_scale_page_layout_view: int = field(
        default=0,
        metadata={
            "name": "zoomScalePageLayoutView",
            "type": "Attribute",
        },
    )
    workbook_view_id: int = field(
        metadata={
            "name": "workbookViewId",
            "type": "Attribute",
        }
    )
