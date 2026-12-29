from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_path2_d import CtPath2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPath2Dlist:
    class Meta:
        name = "CT_Path2DList"

    path: list[CtPath2D] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
