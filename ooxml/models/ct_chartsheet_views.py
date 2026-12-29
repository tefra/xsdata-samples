from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_chartsheet_view import CtChartsheetView
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartsheetViews:
    class Meta:
        name = "CT_ChartsheetViews"

    sheet_view: list[CtChartsheetView] = field(
        default_factory=list,
        metadata={
            "name": "sheetView",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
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
