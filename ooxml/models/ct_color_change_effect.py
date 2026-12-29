from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_1 import CtColor1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtColorChangeEffect:
    class Meta:
        name = "CT_ColorChangeEffect"

    clr_from: CtColor1 = field(
        metadata={
            "name": "clrFrom",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    clr_to: CtColor1 = field(
        metadata={
            "name": "clrTo",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    use_a: bool = field(
        default=True,
        metadata={
            "name": "useA",
            "type": "Attribute",
        },
    )
