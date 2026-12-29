from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_resize_handles_str import StResizeHandlesStr

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtResizeHandles:
    class Meta:
        name = "CT_ResizeHandles"

    val: StResizeHandlesStr = field(
        default=StResizeHandlesStr.REL,
        metadata={
            "type": "Attribute",
        },
    )
