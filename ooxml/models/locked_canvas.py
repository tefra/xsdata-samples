from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_gvml_group_shape import CtGvmlGroupShape

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/lockedCanvas"


@dataclass(kw_only=True)
class LockedCanvas(CtGvmlGroupShape):
    class Meta:
        name = "lockedCanvas"
        namespace = (
            "http://schemas.openxmlformats.org/drawingml/2006/lockedCanvas"
        )
