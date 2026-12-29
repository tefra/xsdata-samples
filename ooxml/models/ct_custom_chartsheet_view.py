from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cs_page_setup import CtCsPageSetup
from ooxml.models.ct_header_footer_3 import CtHeaderFooter3
from ooxml.models.ct_page_margins_2 import CtPageMargins2
from ooxml.models.st_sheet_state import StSheetState

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomChartsheetView:
    class Meta:
        name = "CT_CustomChartsheetView"

    page_margins: CtPageMargins2 | None = field(
        default=None,
        metadata={
            "name": "pageMargins",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_setup: CtCsPageSetup | None = field(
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
    state: StSheetState = field(
        default=StSheetState.VISIBLE,
        metadata={
            "type": "Attribute",
        },
    )
    zoom_to_fit: bool = field(
        default=False,
        metadata={
            "name": "zoomToFit",
            "type": "Attribute",
        },
    )
