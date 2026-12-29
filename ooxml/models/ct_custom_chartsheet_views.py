from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_chartsheet_view import CtCustomChartsheetView

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomChartsheetViews:
    class Meta:
        name = "CT_CustomChartsheetViews"

    custom_sheet_view: list[CtCustomChartsheetView] = field(
        default_factory=list,
        metadata={
            "name": "customSheetView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
