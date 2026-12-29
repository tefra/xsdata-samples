from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtChartsheetPr:
    class Meta:
        name = "CT_ChartsheetPr"

    tab_color: CtColor3 | None = field(
        default=None,
        metadata={
            "name": "tabColor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    published: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    code_name: str | None = field(
        default=None,
        metadata={
            "name": "codeName",
            "type": "Attribute",
        },
    )
