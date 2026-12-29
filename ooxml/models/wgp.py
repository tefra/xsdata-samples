from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_wordprocessing_group import CtWordprocessingGroup

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class Wgp(CtWordprocessingGroup):
    class Meta:
        name = "wgp"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
