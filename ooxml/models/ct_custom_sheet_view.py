from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_header_footer_3 import CtHeaderFooter3
from ooxml.models.ct_page_break import CtPageBreak
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.ct_page_setup_2 import CtPageSetup2
from ooxml.models.ct_pane import CtPane
from ooxml.models.ct_print_options import CtPrintOptions
from ooxml.models.ct_selection import CtSelection
from ooxml.models.st_sheet_state import StSheetState
from ooxml.models.st_sheet_view_type import StSheetViewType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomSheetView:
    class Meta:
        name = "CT_CustomSheetView"

    pane: CtPane | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    selection: CtSelection | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    row_breaks: CtPageBreak | None = field(
        default=None,
        metadata={
            "name": "rowBreaks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    col_breaks: CtPageBreak | None = field(
        default=None,
        metadata={
            "name": "colBreaks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_margins: CtPageMargins2 | None = field(
        default=None,
        metadata={
            "name": "pageMargins",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    print_options: CtPrintOptions | None = field(
        default=None,
        metadata={
            "name": "printOptions",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_setup: CtPageSetup2 | None = field(
        default=None,
        metadata={
            "name": "pageSetup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    header_footer: CtHeaderFooter3 | None = field(
        default=None,
        metadata={
            "name": "headerFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    auto_filter: CtAutoFilter | None = field(
        default=None,
        metadata={
            "name": "autoFilter",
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
    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    scale: int = field(
        default=100,
        metadata={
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
    show_page_breaks: bool = field(
        default=False,
        metadata={
            "name": "showPageBreaks",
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
    show_row_col: bool = field(
        default=True,
        metadata={
            "name": "showRowCol",
            "type": "Attribute",
        },
    )
    outline_symbols: bool = field(
        default=True,
        metadata={
            "name": "outlineSymbols",
            "type": "Attribute",
        },
    )
    zero_values: bool = field(
        default=True,
        metadata={
            "name": "zeroValues",
            "type": "Attribute",
        },
    )
    fit_to_page: bool = field(
        default=False,
        metadata={
            "name": "fitToPage",
            "type": "Attribute",
        },
    )
    print_area: bool = field(
        default=False,
        metadata={
            "name": "printArea",
            "type": "Attribute",
        },
    )
    filter: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show_auto_filter: bool = field(
        default=False,
        metadata={
            "name": "showAutoFilter",
            "type": "Attribute",
        },
    )
    hidden_rows: bool = field(
        default=False,
        metadata={
            "name": "hiddenRows",
            "type": "Attribute",
        },
    )
    hidden_columns: bool = field(
        default=False,
        metadata={
            "name": "hiddenColumns",
            "type": "Attribute",
        },
    )
    state: StSheetState = field(
        default=StSheetState.VISIBLE,
        metadata={
            "type": "Attribute",
        },
    )
    filter_unique: bool = field(
        default=False,
        metadata={
            "name": "filterUnique",
            "type": "Attribute",
        },
    )
    view: StSheetViewType = field(
        default=StSheetViewType.NORMAL,
        metadata={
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
    top_left_cell: str | None = field(
        default=None,
        metadata={
            "name": "topLeftCell",
            "type": "Attribute",
        },
    )
