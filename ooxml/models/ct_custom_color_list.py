from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_color import CtCustomColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtCustomColorList:
    class Meta:
        name = "CT_CustomColorList"

    cust_clr: list[CtCustomColor] = field(
        default_factory=list,
        metadata={
            "name": "custClr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
