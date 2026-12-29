from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartsheetView:
    class Meta:
        name = "CT_ChartsheetView"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    tab_selected: bool = field(
        default=False,
        metadata={
            "name": "tabSelected",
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
    workbook_view_id: int = field(
        metadata={
            "name": "workbookViewId",
            "type": "Attribute",
        }
    )
    zoom_to_fit: bool = field(
        default=False,
        metadata={
            "name": "zoomToFit",
            "type": "Attribute",
        },
    )
