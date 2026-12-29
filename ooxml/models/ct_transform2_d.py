from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTransform2D:
    class Meta:
        name = "CT_Transform2D"

    off: CtPoint2D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext: CtPositiveSize2D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    rot: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    flip_h: bool = field(
        default=False,
        metadata={
            "name": "flipH",
            "type": "Attribute",
        },
    )
    flip_v: bool = field(
        default=False,
        metadata={
            "name": "flipV",
            "type": "Attribute",
        },
    )
