from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_inline import CtInline

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class Inline(CtInline):
    class Meta:
        name = "inline"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
