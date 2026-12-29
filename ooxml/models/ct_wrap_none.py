from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtWrapNone:
    class Meta:
        name = "CT_WrapNone"
