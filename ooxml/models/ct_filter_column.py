from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_filter import CtColorFilter
from ooxml.models.ct_custom_filters import CtCustomFilters
from ooxml.models.ct_dynamic_filter import CtDynamicFilter
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_filters import CtFilters
from ooxml.models.ct_icon_filter import CtIconFilter
from ooxml.models.ct_top10 import CtTop10

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFilterColumn:
    class Meta:
        name = "CT_FilterColumn"

    choice: (
        CtFilters
        | CtTop10
        | CtCustomFilters
        | CtDynamicFilter
        | CtColorFilter
        | CtIconFilter
        | CtExtensionList3
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "filters",
                    "type": CtFilters,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "top10",
                    "type": CtTop10,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "customFilters",
                    "type": CtCustomFilters,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "dynamicFilter",
                    "type": CtDynamicFilter,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "colorFilter",
                    "type": CtColorFilter,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "iconFilter",
                    "type": CtIconFilter,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "extLst",
                    "type": CtExtensionList3,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        },
    )
    col_id: int = field(
        metadata={
            "name": "colId",
            "type": "Attribute",
        }
    )
    hidden_button: bool = field(
        default=False,
        metadata={
            "name": "hiddenButton",
            "type": "Attribute",
        },
    )
    show_button: bool = field(
        default=True,
        metadata={
            "name": "showButton",
            "type": "Attribute",
        },
    )
