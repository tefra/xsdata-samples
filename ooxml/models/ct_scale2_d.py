from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ratio import CtRatio

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtScale2D:
    class Meta:
        name = "CT_Scale2D"

    sx: CtRatio = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    sy: CtRatio = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
