from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtGradientStop2:
    class Meta:
        name = "CT_GradientStop"

    color: CtColor3 = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    position: float = field(
        metadata={
            "type": "Attribute",
        }
    )
