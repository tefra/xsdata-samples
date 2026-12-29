from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_anchor import CtAnchor

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class Anchor(CtAnchor):
    class Meta:
        name = "anchor"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
