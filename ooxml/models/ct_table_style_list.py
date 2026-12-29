from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_table_style_1 import CtTableStyle1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableStyleList:
    class Meta:
        name = "CT_TableStyleList"

    tbl_style: list[CtTableStyle1] = field(
        default_factory=list,
        metadata={
            "name": "tblStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    def_value: str = field(
        metadata={
            "name": "def",
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
