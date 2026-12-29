from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_frame_scrollbar import StFrameScrollbar

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFrameScrollbar:
    class Meta:
        name = "CT_FrameScrollbar"

    val: StFrameScrollbar = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
